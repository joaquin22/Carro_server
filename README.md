# Servidor Flask — telemetría HC-SR04

## Correr

```bash
cd /home/joaco/Documentos/Uls/Robotica/servidor
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python3 app.py
```

Abrir: http://localhost:5000

## API (solo lectura del sensor)

| Método | Ruta | Uso |
|---|---|---|
| POST | /api/distancia | ESP32 envía `{"distancia_cm": 45.2, "dispositivo": "esp32"}` |
| GET | /api/distancia | Última lectura + `limite_cm` |

El panel `/` muestra la última distancia y el video en vivo
(`http://10.102.60.21:81/stream` en un iframe).

## Probar sin el ESP32

```bash
curl -X POST localhost:5000/api/distancia \
  -H 'Content-Type: application/json' -d '{"distancia_cm": 32.5}'
curl localhost:5000/api/distancia
```

## Conectar el ESP32

1. Activa `Telemetria.h` en `carro_servos/` (viene desactivado para no pelear con el BLE).
2. En la misma red WiFi que el PC, apunta a `http://IP_DEL_PC:5000`.
3. Reporta cada 1-2 s (no en cada `loop`, el `pulseIn` + HTTP bloquean).
