from app.core.database import get_db


class ChatMemory:

    @staticmethod
    async def save_message(session_id, role, content):

        db = get_db()

        await db.chat_history.insert_one(
            {
                "session_id": session_id,
                "role": role,
                "content": content
            }
        )

    @staticmethod
    async def get_history(session_id):

        db = get_db()

        messages = await db.chat_history.find(
            {"session_id": session_id}
        ).to_list(50)

        history = []

        for msg in messages:
            history.append(
                {
                    "role": msg["role"],
                    "content": msg["content"]
                }
            )

        return history