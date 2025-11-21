import socketio
import time
import random

sio = socketio.Client()

# ID aleatorio para simular una placa física
DEVICE_ID = f"esp32_{random.randint(1000,9999)}"


# -----------------------------------
#   EVENTOS DEL CLIENTE
# -----------------------------------
@sio.event
def connect():
    print("[+] Conectado al servidor")

    # Enviar registro
    sio.emit("register", {"device_id": DEVICE_ID})


@sio.event
def disconnect():
    print("[-] Desconectado del servidor")


@sio.on("server_msg")
def on_server_msg(data):
    print("[SERVER]", data["msg"])


@sio.on("private")
def on_private(data):
    print("[PRIVATE]", data["msg"])


@sio.on("broadcast")
def on_broadcast(data):
    print("[BROADCAST]", data)


# -----------------------------------
#   INICIAR CONEXIÓN
# -----------------------------------
print(f"Iniciando cliente con ID: {DEVICE_ID}")

sio.connect("http://localhost:8007")

# Loop para mantenerlo vivo
while True:
    time.sleep(10)
