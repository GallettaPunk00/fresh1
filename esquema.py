#        📡 HC-SR04
#            │
#            ▼
#    [ESP32 SENSOR]
#  Detecta movimiento
#            │
#            ▼ (HTTP POST)
#    /webhook del servidor
#            │
#            ▼
#  [Servidor Flask-SocketIO]
#  │  Recibe "Movimiento detectado"
#  │  Decide:
#  │     → enviar broadcast
#  │     → enviar privado a clienteX
#  │
#  ├── broadcast → a todos los clientes
#  └── private("cliente2") → solo a uno
#            │
#            ▼
#     [ESP32 CLIENTES]
#     LED, buzzer, relé, etc.
