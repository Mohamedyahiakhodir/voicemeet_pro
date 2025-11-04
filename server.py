from flask import Flask, render_template, request
from flask_socketio import SocketIO, join_room, leave_room, emit
import eventlet

app = Flask(__name__)
app.config['SECRET_KEY'] = 'voicemeet-pro-secret'
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route("/")
def index():
    return render_template("index.html")

@socketio.on("join")
def on_join(data):
    room = (data or {}).get("room")
    if not room:
        return
    join_room(room)
    emit("system", {"text": f"🟢 انضممت إلى الغرفة: {room}"}, room=request.sid)

@socketio.on("leave")
def on_leave(data):
    room = (data or {}).get("room")
    if not room:
        return
    leave_room(room)
    emit("system", {"text": f"🔴 غادرت الغرفة: {room}"}, room=request.sid)

@socketio.on("message")
def on_message(data):
    room = (data or {}).get("room")
    text = (data or {}).get("text", "").strip()
    if room and text:
        emit("chat", {"text": text}, room=room)

@socketio.on("signal")
def on_signal(data):
    room = (data or {}).get("room")
    if not room:
        return
    emit("signal", data, room=room, include_self=False)

if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000)

