"""RESPONSABLE: Miembro 7"""
from dataclasses import dataclass

from simulador.proceso import Proceso, Estado


@dataclass
class Estadisticas:
    por_proceso: list[dict]   # {id, arribo, ingreso_listo, irrupcion, fin, tr, te}
    promedio_tr: float
    promedio_te: float
    rendimiento: float        # procesos terminados / tiempo total (trabajos por unidad de tiempo)
    # fragmentación externa a lo largo de la simulación
    frag_externa_instantes: int = 0       # en cuántos instantes hubo
    frag_externa_max: int = 0             # la mayor medida (K)
    frag_externa_t_max: int | None = None # primer instante en que se dio esa mayor medida


def calcular_estadisticas(procesos: list[Proceso], tiempo_total: int,
                          historial_frag: list[tuple[int, int]] | None = None) -> Estadisticas:
    """procesos: todos Terminados. tiempo_total: instante en que terminó el último.
    historial_frag: [(t, fragmentación externa en K)] de cada instante (Simulador.historial_frag)."""
    terminados = [p for p in procesos if p.estado == Estado.TERMINADO]

    por_proceso = []
    suma_tr = 0
    suma_te = 0

    for p in terminados:
        por_proceso.append({
            "id": p.id,
            "arribo": p.arribo,
            "ingreso_listo": p.ingreso_listo,
            "irrupcion": p.irrupcion,
            "fin": p.fin,
            "tr": p.tiempo_retorno,
            "te": p.tiempo_espera,
        })
        suma_tr += p.tiempo_retorno
        suma_te += p.tiempo_espera

    n = len(terminados)
    promedio_tr = suma_tr / n if n > 0 else 0.0
    promedio_te = suma_te / n if n > 0 else 0.0
    rendimiento = n / tiempo_total if tiempo_total > 0 else 0.0

    con_frag = [(t, k) for t, k in (historial_frag or []) if k > 0]
    t_max, frag_max = max(con_frag, key=lambda x: (x[1], -x[0]), default=(None, 0))

    return Estadisticas(
        por_proceso=por_proceso,
        promedio_tr=promedio_tr,
        promedio_te=promedio_te,
        rendimiento=rendimiento,
        frag_externa_instantes=len(con_frag),
        frag_externa_max=frag_max,
        frag_externa_t_max=t_max,
    )
