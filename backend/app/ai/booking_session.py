from app.core import database


class BookingSession:

    @staticmethod
    def collection():
        if database.db is None:
            raise Exception("Database not connected")

        return database.db["booking_sessions"]

    @staticmethod
    async def get_session(session_id):
        return await BookingSession.collection().find_one(
            {"session_id": session_id}
        )

    @staticmethod
    async def create_session(session_id, data):
        data["session_id"] = session_id

        await BookingSession.collection().update_one(
            {"session_id": session_id},
            {"$set": data},
            upsert=True
        )

    @staticmethod
    async def update_session(session_id, data):
        await BookingSession.collection().update_one(
            {"session_id": session_id},
            {"$set": data}
        )

    @staticmethod
    async def delete_session(session_id):
        await BookingSession.collection().delete_one(
            {"session_id": session_id}
        )