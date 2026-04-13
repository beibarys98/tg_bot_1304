from groq import Groq
from core.config import GROQ_API_KEY
from database.db import get_conn

client = Groq(api_key=GROQ_API_KEY)


def save_message(telegram_user_id: int, role: str, content: str):
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO ai_messages (telegram_user_id, role, content) VALUES (?, ?, ?)",
            (telegram_user_id, role, content),
        )


def get_history(telegram_user_id: int, limit: int = 8):
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            SELECT role, content
            FROM ai_messages
            WHERE telegram_user_id = ?
            ORDER BY id DESC
            LIMIT ?
            """,
            (telegram_user_id, limit),
        )
        rows = list(reversed(cur.fetchall()))
        return [{"role": role, "content": content} for role, content in rows]


def get_ai_response(telegram_user_id: int, prompt: str) -> str:
    history = get_history(telegram_user_id)

    messages = [
        {
            "role": "system",
            "content": (
                "Ты университетский AI-помощник. "
                "Помогай студентам и преподавателям с учёбой, конспектами, объяснением тем, "
                "планированием подготовки, тестами, идеями для проектов и письмами. "
                "Отвечай понятно, по шагам и без лишней воды."
            ),
        }
    ]

    messages.extend(history)
    messages.append({"role": "user", "content": prompt})

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=messages,
            temperature=0.6,
            max_tokens=900,
        )

        answer = response.choices[0].message.content

        save_message(telegram_user_id, "user", prompt)
        save_message(telegram_user_id, "assistant", answer)

        return answer

    except Exception as e:
        return f"⚠️ Ошибка AI: {e}"