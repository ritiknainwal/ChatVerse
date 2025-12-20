from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from db import engine, SessionLocal
from models import Base, User, Chat, Message
from chat_providers import get_llm_response

Base.metadata.create_all(engine)

app = Flask(__name__)
CORS(app)

def get_or_create_user(session, email: str, display_name: str = "Guest"):
    user = session.query(User).filter_by(email=email).first()
    if not user:
        user = User(email=email, display_name=display_name)
        session.add(user)
        session.commit()
    return user

@app.route("/")
def home():
    return render_template("index.html")

@app.post("/api/chat/start")
def start_chat():
    data = request.get_json(force=True)
    email = data.get("email", "guest@example.com")
    title = data.get("title", "New Chat")
    session = SessionLocal()
    try:
        user = get_or_create_user(session, email)
        chat = Chat(user_id=user.id, title=title)
        session.add(chat)
        session.commit()
        return jsonify({"chat_id": chat.id})
    finally:
        session.close()

@app.get("/api/chat/<int:chat_id>/history")
def chat_history(chat_id):
    session = SessionLocal()
    try:
        messages = (
            session.query(Message)
            .filter_by(chat_id=chat_id)
            .order_by(Message.created_at.asc())
            .all()
        )
        return jsonify([
            {"id": m.id, "role": m.role, "content": m.content, "created_at": str(m.created_at)}
            for m in messages
        ])
    finally:
        session.close()

@app.post("/api/chat/<int:chat_id>/message")
def send_message(chat_id):
    data = request.get_json(force=True)
    user_text = data.get("content", "")
    session = SessionLocal()
    try:
        um = Message(chat_id=chat_id, role="user", content=user_text)
        session.add(um)
        session.commit()

        history = (
            session.query(Message)
            .filter_by(chat_id=chat_id)
            .order_by(Message.created_at.asc())
            .all()
        )
        messages = [{"role": m.role, "content": m.content} for m in history]

        reply = get_llm_response(messages)

        am = Message(chat_id=chat_id, role="assistant", content=reply)
        session.add(am)
        session.commit()
        return jsonify({"reply": reply})
    finally:
        session.close()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
