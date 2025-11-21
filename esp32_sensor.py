import machine
import time
import urequests
import network

# -----------------------------------
# WIFI
# -----------------------------------
WIFI_SSID = "TU_WIFI"
WIFI_PASS = "TU_PASSWORD"
SERVER_URL = "http://TU_IP:8007/webhook"  # Cambia TU_IP por la IP del servidor

wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect(WIFI_SSID, WIFI_PASS)

print("Conectando al WiFi...")
while not wifi.isconnected():
    time.sleep(0.5)

print("WiFi conectado:", wifi.ifconfig())

# -----------------------------------
# HC-SR04: Trigger y Echo
# -----------------------------------
trigger = machine.Pin(5, machine.Pin.OUT)
echo = machine.Pin(18, machine.Pin.IN)

def medir_distancia():
    trigger.off()
    time.sleep_us(2)
    trigger.on()
    time.sleep_us(10)
    trigger.off()

    while echo.value() == 0:
        inicio = time.ticks_us()

    while echo.value() == 1:
        fin = time.ticks_us()

    duracion = fin - inicio
    distancia = (duracion * 0.0343) / 2  # cm
    return distancia


# -----------------------------------
# Webhook
# -----------------------------------
def enviar_webhook(mensaje):
    data = {
        "device_id": "sensor01",
        "msg": mensaje
    }
    print("Enviando webhook:", data)

    try:
        r = urequests.post(SERVER_URL, json=data)
        print("Respuesta servidor:", r.text)
        r.close()
    except Exception as e:
        print("Error enviando webhook:", e)


# -----------------------------------
# LOOP PRINCIPAL
# -----------------------------------
print("Sensor listo…")

while True:
    distancia = medir_distancia()
    print("Distancia:", distancia, "cm")

    if distancia < 30:  # Puedes ajustar
        enviar_webhook("Movimiento detectado")

    time.sleep(1)
