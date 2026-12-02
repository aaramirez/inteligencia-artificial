"""Motor de reglas de producción para un mini sistema experto (capítulo 10).

Dos formas de razonar con la misma base de reglas:

1. Hacia adelante (como los sistemas OPS5 y XCON): una MEMORIA DE TRABAJO con hechos y un ciclo
   reconocer-actuar: (a) reconocer: buscar las reglas cuyas condiciones se cumplen (el CONJUNTO
   CONFLICTO); (b) resolver el conflicto: elegir una con una estrategia; (c) actuar: disparar la
   regla y agregar su conclusión. Una regla no se dispara dos veces (refracción).
   Estrategias: 'orden' (la primera del archivo), 'prioridad' (la de mayor saliencia),
   'especificidad' (la de más condiciones) y 'reciente' (la que usa el hecho más nuevo).

2. Hacia atrás con preguntas (como MYCIN): parte de las conclusiones posibles (diagnostico_...),
   busca reglas que las concluyan y, cuando le falta un dato que ninguna regla deduce, se lo
   pregunta al operador. En cada pregunta se puede responder «por qué» (qué regla está probando)
   y al final se puede pedir «cómo» llegó a cada conclusión.

Factores de certeza al estilo MYCIN (Shortliffe y Buchanan, 1975): una regla aporta
FC = FC_regla · mínimo(FC de sus premisas); dos aportes positivos al mismo hecho se combinan
como a + b·(1 − a). Un hecho se da por establecido si su FC supera el umbral 0,2.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

UMBRAL = 0.2
RUTA_REGLAS_R1 = Path(__file__).resolve().parent / "reglas_r1.txt"


@dataclass
class Regla:
    nombre: str
    condiciones: list          # lista de (hecho, negada)
    conclusion: str
    fc: float = 1.0
    prioridad: int = 0

    def __str__(self):
        si = " Y ".join(("NO " if neg else "") + h for h, neg in self.condiciones)
        return f"{self.nombre}: SI {si} ENTONCES {self.conclusion} (FC {self.fc:g})"


@dataclass
class Base:
    reglas: list = field(default_factory=list)
    preguntas: dict = field(default_factory=dict)   # hecho -> texto

    @classmethod
    def desde_archivo(cls, ruta=RUTA_REGLAS_R1) -> "Base":
        return cls.desde_texto(Path(ruta).read_text(encoding="utf-8"))

    @classmethod
    def desde_texto(cls, texto: str) -> "Base":
        b = cls()
        for linea in texto.splitlines():
            linea = linea.split("#")[0].strip()
            if not linea:
                continue
            if linea.startswith("PREGUNTA "):
                hecho, pregunta = linea[len("PREGUNTA "):].split(":", 1)
                b.preguntas[hecho.strip()] = pregunta.strip()
                continue
            m = re.match(r"(\w+):\s*SI\s+(.+?)\s+ENTONCES\s+(\w+)(.*)$", linea)
            if not m:
                raise ValueError(f"no entiendo la regla «{linea}»")
            nombre, si, conclusion, resto = m.groups()
            condiciones = []
            for parte in re.split(r"\s+Y\s+", si):
                parte = parte.strip()
                negada = parte.startswith("NO ")
                condiciones.append((parte[3:].strip() if negada else parte, negada))
            fc = re.search(r"FC\s+([\d.]+)", resto)
            prioridad = re.search(r"PRIORIDAD\s+(-?\d+)", resto)
            b.reglas.append(Regla(nombre, condiciones, conclusion,
                                  float(fc.group(1)) if fc else 1.0,
                                  int(prioridad.group(1)) if prioridad else 0))
        return b

    def es_preguntable(self, hecho) -> bool:
        return hecho in self.preguntas and not any(r.conclusion == hecho for r in self.reglas)


def combinar(a: float, b: float) -> float:
    """Combinación de dos factores de certeza positivos (MYCIN)."""
    return a + b * (1 - a)


@dataclass
class Justificacion:
    regla: Regla
    premisas: list       # (hecho, negada, fc) usados al disparar
    aporte: float


class Sistema:
    def __init__(self, base: Base):
        self.base = base
        self.memoria: dict = {}            # hecho -> FC (memoria de trabajo)
        self.edad: dict = {}               # hecho -> momento en que entró (para 'reciente')
        self.reloj = 0
        self.justificaciones: dict = {}    # hecho -> [Justificacion]
        self.disparadas: list = []         # nombres de reglas en el orden en que se dispararon
        self.bitacora: list = []

    # ----- memoria de trabajo -------------------------------------------------
    def afirmar(self, hecho: str, fc: float = 1.0, justificacion: Justificacion | None = None):
        anterior = self.memoria.get(hecho)
        self.memoria[hecho] = fc if anterior is None else combinar(anterior, fc)
        self.reloj += 1
        self.edad[hecho] = self.reloj
        if justificacion:
            self.justificaciones.setdefault(hecho, []).append(justificacion)

    def cierto(self, hecho) -> float:
        return self.memoria.get(hecho, 0.0)

    def _cumple(self, regla: Regla):
        """Devuelve la lista de premisas con su FC si todas se cumplen; si no, None."""
        usadas = []
        for hecho, negada in regla.condiciones:
            fc = self.cierto(hecho)
            if negada:
                if fc > UMBRAL:
                    return None
                usadas.append((hecho, True, 1.0))
            else:
                if fc <= UMBRAL:
                    return None
                usadas.append((hecho, False, fc))
        return usadas

    # ----- 1. hacia adelante: ciclo reconocer-actuar ----------------------------
    def conjunto_conflicto(self):
        return [(r, u) for r in self.base.reglas if r.nombre not in self.disparadas
                and (u := self._cumple(r)) is not None]

    def resolver(self, conflicto, estrategia: str):
        if estrategia == "orden":
            return conflicto[0]
        if estrategia == "prioridad":
            return max(conflicto, key=lambda ru: ru[0].prioridad)        # empate: la primera
        if estrategia == "especificidad":
            return max(conflicto, key=lambda ru: len(ru[0].condiciones))
        if estrategia == "reciente":
            def recencia(ru):
                return max((self.edad.get(h, 0) for h, neg, _ in ru[1] if not neg), default=0)
            return max(conflicto, key=recencia)
        raise ValueError(f"estrategia desconocida: {estrategia}")

    def adelante(self, hechos, estrategia: str = "orden", parar_en_diagnostico: bool = True):
        """Corre el ciclo reconocer-actuar. Devuelve los diagnósticos {hecho: FC}.

        hechos: iterable de nombres (FC 1) o dict hecho -> FC.
        Si parar_en_diagnostico, se detiene con el primer diagnostico_ (así se ve que la estrategia
        de resolución de conflictos cambia la conclusión).
        """
        items = hechos.items() if isinstance(hechos, dict) else ((h, 1.0) for h in hechos)
        for h, fc in items:
            self.afirmar(h, fc)
        ciclo = 0
        while True:
            conflicto = self.conjunto_conflicto()
            if not conflicto:
                self.bitacora.append(f"ciclo {ciclo + 1}: conjunto conflicto vacío, fin")
                break
            ciclo += 1
            regla, usadas = self.resolver(conflicto, estrategia)
            aporte = regla.fc * min((fc for _, _, fc in usadas), default=1.0)
            self.bitacora.append(f"ciclo {ciclo}: conflicto {{{', '.join(r.nombre for r, _ in conflicto)}}}"
                                 f" -> dispara {regla.nombre}: {regla.conclusion} (FC {aporte:.2f})")
            self.disparadas.append(regla.nombre)
            self.afirmar(regla.conclusion, aporte, Justificacion(regla, usadas, aporte))
            if parar_en_diagnostico and regla.conclusion.startswith("diagnostico_"):
                break
        return self.diagnosticos()

    def diagnosticos(self):
        return {h: round(fc, 3) for h, fc in sorted(self.memoria.items(), key=lambda x: -x[1])
                if h.startswith("diagnostico_") and fc > UMBRAL}

    # ----- 2. hacia atrás con preguntas (estilo MYCIN) ----------------------------
    def consultar(self, responder, metas=None):
        """Prueba cada diagnóstico posible. responder(hecho, pregunta, por_que) -> True/False o un FC.

        por_que es el texto que explica por qué se hace la pregunta (la regla que se está probando y
        la cadena de metas); quien responde puede mostrarlo si el operador escribe «por qué».
        """
        metas = metas or list(dict.fromkeys(r.conclusion for r in self.base.reglas
                                            if r.conclusion.startswith("diagnostico_")))
        self._preguntados = set()
        for meta in metas:
            self._establecer(meta, responder, [])
        return self.diagnosticos()

    def _establecer(self, hecho, responder, pila):
        if hecho in self.memoria or hecho in self._preguntados:
            return self.cierto(hecho)
        if self.base.es_preguntable(hecho):
            self._preguntados.add(hecho)
            por_que = self._por_que(hecho, pila)
            r = responder(hecho, self.base.preguntas[hecho], por_que)
            fc = (1.0 if r else 0.0) if isinstance(r, bool) else float(r)
            self.bitacora.append(f"pregunta {hecho}: {'sí' if fc > UMBRAL else 'no'}")
            if fc > 0:
                self.afirmar(hecho, fc)
            return fc
        for regla in self.base.reglas:
            if regla.conclusion != hecho or regla.nombre in self.disparadas:
                continue
            usadas = []
            for h, negada in regla.condiciones:
                fc = self._establecer(h, responder, pila + [(regla, h)])
                if negada:
                    if fc > UMBRAL:
                        break
                    usadas.append((h, True, 1.0))
                else:
                    if fc <= UMBRAL:
                        break
                    usadas.append((h, False, fc))
            else:
                aporte = regla.fc * min((fc for _, _, fc in usadas), default=1.0)
                self.disparadas.append(regla.nombre)
                self.afirmar(hecho, aporte, Justificacion(regla, usadas, aporte))
        return self.cierto(hecho)

    def _por_que(self, hecho, pila):
        if not pila:
            return f"Necesito saber {hecho}."
        lineas = []
        for regla, sub in reversed(pila):
            lineas.append(f"Porque estoy probando la regla {regla} y para eso necesito {sub}.")
        return "\n".join(lineas)

    # ----- explicación -----------------------------------------------------------
    def como(self, hecho, nivel: int = 0) -> str:
        """Explica CÓMO se llegó a un hecho: las reglas que lo concluyeron y de dónde salieron sus premisas."""
        sangria = "  " * nivel
        if hecho not in self.justificaciones:
            if hecho in self.memoria:
                return f"{sangria}{hecho} (FC {self.memoria[hecho]:.2f}): lo dijo el operador"
            return f"{sangria}{hecho}: no establecido"
        lineas = [f"{sangria}{hecho} (FC {self.memoria[hecho]:.2f})"]
        for j in self.justificaciones[hecho]:
            lineas.append(f"{sangria}  por {j.regla}  aporta {j.aporte:.2f}")
            for h, negada, _ in j.premisas:
                if negada:
                    lineas.append(f"{sangria}    NO {h}: no se estableció")
                else:
                    lineas.append(self.como(h, nivel + 2))
        return "\n".join(lineas)
