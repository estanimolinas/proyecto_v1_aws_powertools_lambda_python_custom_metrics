# Custom Metrics con AWS Lambda Powertools (Python)

Proyecto de práctica personal para aprender [AWS Lambda Powertools for Python](https://github.com/aws-powertools/powertools-lambda-python), enfocado en los módulos `metrics` y `logger`.

Simula el flujo de un voice bot (3 eventos: llamada recibida, consulta a un servicio externo, cierre de llamada) con datos 100% ficticios, para entender cómo Powertools genera [Amazon CloudWatch Embedded Metric Format (EMF)](https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch_Embedded_Metric_Format.html) automáticamente, en vez de armar el JSON a mano.

## Qué muestra

- `single_metric()` para emitir métricas custom con namespace y dimensiones propias.
- Separación entre **dimensions** (categóricas, cardinalidad baja — controlan el costo en CloudWatch) y **metadata** (identificadores únicos por evento, que no generan series de métrica nuevas).
- `Logger` con `append_keys()` para correlacionar todos los logs de un mismo evento sin repetir el identificador en cada línea.

## Cómo correrlo

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
POWERTOOLS_SERVICE_NAME=demo python3 simulate_voicebot.py
```

Cada línea de la salida es un JSON EMF válido, listo para ser interpretado por CloudWatch si se shippea a un log group (vía CloudWatch Agent en EC2, o automáticamente en Lambda).
