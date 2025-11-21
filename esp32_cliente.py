import socketio
import machine
import network
import time

# -----------------------------------
# WIFI
# -----------------------------------
WIFI_SSID = "TU_WIFI"
WIFI_PASS = "TU_PASSWORD"

wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(WIFI_SSID, WIFI_PASS)

print("Conectando al WiFi...")
while not wifi.isconnected():
    time.sleep(0.5)

print("WiFi conectado:", wifi.ifconfig())

# -----------------------------------
# SOCKET.IO
# -----------------------------------
sio = socketio.Client()

DEVICE_ID = "cliente_esp32_01"  # puedes asignar según la placa

led = machine.Pin(2, machine.Pin.OUT)  # LED para indicar eventos

@sio.event
def connect():
    print("[+] Conectado al servidor")
    sio.emit("register", {"device_id": DEVICE_ID})

@sio.event
def disconnect():
    print("[-] Desconectado del servidor")

@sio.on("server_msg")
def msg(data):
    print("[SERVER]", data["msg"])

@sio.on("private")
def private(data):
    print("[PRIVATE]", data["msg"])
    led.on()
    time.sleep(0.3)
    led.off()

@sio.on("broadcast")
def broadcast(data):
    print("[BROADCAST]", data)
    led.on()
    time.sleep(0.1)
    led.off()

# -----------------------------------
# INICIAR
# -----------------------------------
print("Conectando a Socket.IO…")
sio.connect("http://TU_IP:8007")

while True:
    time.sleep(1)
