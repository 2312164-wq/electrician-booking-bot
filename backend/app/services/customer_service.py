from app.core.database import get_db


class CustomerService:

    @staticmethod
    async def create_customer(data: dict):

        db = get_db()
        result = await db["customers"].insert_one(data)

        return str(result.inserted_id)

    @staticmethod
    async def get_customer_by_phone(phone: str):

        db = get_db()
        customer = await db["customers"].find_one({"phone": phone})

        return customer