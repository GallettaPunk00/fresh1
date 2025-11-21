from flask import Flask, request
from flask_socketio import SocketIO, emit
from datetime import datetime

# IP de VPS (Servidor Privado Virtual) 38.242.239.19

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app, cors_allowed_origins="*")

# -----------------------------------
#   BASE DE DATOS EN MEMORIA
# -----------------------------------
connected_clients = {}      # device_id -> sid
assigned_names = {}         # sid -> clienteX
client_counter = 0          # contador para asignar nombres


# -----------------------------------
#   WEBHOOK PARA ESP32 SENSOR
# -----------------------------------
@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json
    device_id = data.get("device_id")
    msg = data.get("msg")

    print(f"[WEBHOOK] {device_id} → {msg}")

    # Ejemplo: enviar broadcast a todos los clientes
    socketio.emit("broadcast", {
        "from": device_id,
        "msg": msg,
        "timestamp": datetime.now().isoformat()
    })

    return {"status": "OK"}, 200


# -----------------------------------
#   SOCKET.IO EVENTOS BÁSICOS
# -----------------------------------
@socketio.on("connect")
def on_connect():
    print(f"[+] Nuevo cliente conectado SID={request.sid}")
    emit("server_msg", {"msg": "Conexión establecida con el servidor"})


@socketio.on("disconnect")
def on_disconnect():
    sid = request.sid
    name = assigned_names.get(sid, "desconocido")

    print(f"[-] {name} desconectado (SID={sid})")

    # Limpieza
    assigned_names.pop(sid, None)

    for dev, stored_sid in list(connected_clients.items()):
        if stored_sid == sid:
            del connected_clients[dev]
            break


# -----------------------------------
#   REGISTRO DEL CLIENTE
# -----------------------------------
@socketio.on("register")
def on_register(data):
    global client_counter

    device_id = data.get("device_id")
    sid = request.sid

    # Registrar device_id → SID
    connected_clients[device_id] = sid

    # Asignar nombre dinámico
    client_counter += 1
    client_name = f"cliente{client_counter}"
    assigned_names[sid] = client_name

    print(f"[REGISTRO] {client_name} ({device_id}) registrado con SID={sid}")

    emit("server_msg", {
        "msg": f"Registrado como {client_name}"
    })


# -----------------------------------
#   FUNCIÓN: MENSAJE PRIVADO
# -----------------------------------
def send_private(client_name, message):
    # Buscar SID asociado al nombre dinámico
    for sid, name in assigned_names.items():
        if name == client_name:
            socketio.emit("private", {"msg": message}, to=sid)
            print(f"[PRIVATE] → {client_name}: {message}")
            return

    print(f"[ERROR] {client_name} no está conectado.")


# -----------------------------------
#   FUNCIÓN: BROADCAST
# -----------------------------------
def send_broadcast(message):
    socketio.emit("broadcast", {"msg": message})
    print(f"[BROADCAST] {message}")


# -----------------------------------
#   API PARA ENVIAR MENSAJES MANUALES
# -----------------------------------
@app.route("/send_private/<client_name>/<msg>")
def api_private(client_name, msg):
    send_private(client_name, msg)
    return {"status": "OK"}


@app.route("/send_broadcast/<msg>")
def api_broadcast(msg):
    send_broadcast(msg)
    return {"status": "OK"}


# -----------------------------------
#   MAIN
# -----------------------------------
if __name__ == "__main__":
    print("Servidor Socket.IO corriendo en puerto 8007…")
    socketio.run(app, host="0.0.0.0", port=8007)


