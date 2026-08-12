"""
Simula el flujo de un voice bot para practicar AWS Lambda Powertools (metrics y logger).
Todos los datos (CallSid, DNI) son ficticios.
"""

import random
import uuid
from datetime import datetime, timezone

from aws_lambda_powertools import Logger, single_metric
from aws_lambda_powertools.metrics import MetricUnit

NAMESPACE = "VoiceBotDemo"
SERVICE = "traslados"

logger = Logger(service=SERVICE)


def llamada_recibida(call_sid: str) -> None:
    logger.append_keys(call_sid=call_sid)
    logger.info("Llamada recibida")

    with single_metric(name="LlamadaRecibida", unit=MetricUnit.Count, value=1, namespace=NAMESPACE) as metric:
        metric.add_metadata(key="CallSid", value=call_sid)
        metric.add_metadata(key="Timestamp", value=datetime.now(timezone.utc).isoformat())


def consulta_traslado(call_sid: str, dni: str, denuncia_consultada: bool, resultado: str) -> None:
    logger.info("Consultando traslado", extra={"resultado": resultado})

    with single_metric(name="ConsultaTraslado", unit=MetricUnit.Count, value=1, namespace=NAMESPACE) as metric:
        metric.add_dimension(name="DenunciaConsultada", value=str(denuncia_consultada))
        metric.add_dimension(name="Resultado", value=resultado)
        metric.add_metadata(key="CallSid", value=call_sid)
        metric.add_metadata(key="DNI", value=dni)
        metric.add_metadata(key="Timestamp", value=datetime.now(timezone.utc).isoformat())


def llamada_finalizada(call_sid: str, traslado_confirmado: bool, motivo_cierre: str) -> None:
    logger.info("Llamada finalizada", extra={"motivo_cierre": motivo_cierre, "traslado_confirmado": traslado_confirmado})

    with single_metric(name="LlamadaFinalizada", unit=MetricUnit.Count, value=1, namespace=NAMESPACE) as metric:
        metric.add_dimension(name="TrasladoConfirmado", value=str(traslado_confirmado))
        metric.add_dimension(name="MotivoCierre", value=motivo_cierre)
        metric.add_metadata(key="CallSid", value=call_sid)

    logger.remove_keys(["call_sid"])


def simular_llamada(escenario: str) -> None:
    call_sid = f"CA{uuid.uuid4().hex[:20]}"
    dni = str(random.randint(20000000, 45000000))

    llamada_recibida(call_sid)

    if escenario == "exitosa":
        consulta_traslado(call_sid, dni, denuncia_consultada=True, resultado="encontrado")
        llamada_finalizada(call_sid, traslado_confirmado=True, motivo_cierre="completada")
    elif escenario == "no_encontrado":
        consulta_traslado(call_sid, dni, denuncia_consultada=True, resultado="no_encontrado")
        llamada_finalizada(call_sid, traslado_confirmado=False, motivo_cierre="completada")
    elif escenario == "abandonada":
        llamada_finalizada(call_sid, traslado_confirmado=False, motivo_cierre="abandonada")


if __name__ == "__main__":
    for escenario in ["exitosa", "no_encontrado", "abandonada"]:
        simular_llamada(escenario)
