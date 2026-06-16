from app.core import database


class ChatState:

    @staticmethod
    def collection():
        if database.db is None:
            raise Exception("Database not connected")

        return database.db["chat_state"]

    @staticmethod
    async def get(session_id):
        return await ChatState.collection().find_one(
            {"session_id": session_id}
        )

    @staticmethod
    async def set(session_id, data):
        await ChatState.collection().update_one(
            {"session_id": session_id},
            {
                "$set": {
                    "session_id": session_id,
                    **data
                }
            },
            upsert=True
        )

    @staticmethod
    async def delete(session_id):
        await ChatState.collection().delete_one(
            {"session_id": session_id}
        )