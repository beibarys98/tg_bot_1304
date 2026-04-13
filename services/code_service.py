import random
import string
from database.db import get_conn


def generate_numeric_code(length: int = 8) -> str:
    return "".join(random.choices(string.digits, k=length))


def create_registration_code(
    full_name: str,
    role: str,
    institution: str,
    group_name: str = "",
    subject_name: str = "",
    email: str = "",
    telegram_username: str = "",
):
    code = generate_numeric_code(8)

    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            INSERT INTO registrations (
                full_name, role, institution, group_name, subject_name,
                email, telegram_username, verification_code
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                full_name,
                role,
                institution,
                group_name,
                subject_name,
                email,
                telegram_username,
                code,
            ),
        )

    return code


def verify_code_for_telegram(code: str, telegram_user_id: int):
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute(
            "SELECT id, is_verified FROM registrations WHERE verification_code = ?",
            (code,),
        )
        row = cur.fetchone()

        if not row:
            return False, "❌ Код не найден. Проверьте, правильно ли вы его скопировали с сайта."

        reg_id, is_verified = row
        if is_verified:
            return False, "⚠️ Этот код уже использован. Получите новый код на сайте."

        cur.execute(
            "UPDATE registrations SET is_verified = 1, telegram_user_id = ? WHERE id = ?",
            (telegram_user_id, reg_id),
        )

        cur.execute(
            "INSERT OR IGNORE INTO usage_limits (telegram_user_id, requests_count, is_pro) VALUES (?, 0, 0)",
            (telegram_user_id,),
        )

        return True, "✅ Код подтверждён. Аккаунт успешно активирован."


def get_profile_by_telegram_id(telegram_user_id: int):
    with get_conn() as conn:
        cur = conn.cursor()
        return cur.fetchall()