from database.db import get_conn
from core.config import FREE_LIMIT


def ensure_limit_row(telegram_user_id: int):
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            INSERT OR IGNORE INTO usage_limits (telegram_user_id, requests_count, is_pro)
            VALUES (?, 0, 0)
            """,
            (telegram_user_id,),
        )


def can_use_ai(telegram_user_id: int) -> tuple[bool, int, int]:
    ensure_limit_row(telegram_user_id)
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute(
            "SELECT requests_count, is_pro FROM usage_limits WHERE telegram_user_id = ?",
            (telegram_user_id,),
        )
        row = cur.fetchone()
        requests_count, is_pro = row
        if is_pro:
            return True, requests_count, -1
        remaining = max(FREE_LIMIT - requests_count, 0)
        return requests_count < FREE_LIMIT, requests_count, remaining


def increment_ai_usage(telegram_user_id: int):
    ensure_limit_row(telegram_user_id)
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute(
            "UPDATE usage_limits SET requests_count = requests_count + 1 WHERE telegram_user_id = ?",
            (telegram_user_id,),
        )