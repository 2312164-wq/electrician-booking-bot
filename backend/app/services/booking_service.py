import random
import string

from app.core import database



class BookingService:


    @staticmethod
    def collection():

        if database.db is None:

            raise Exception(
                "Database not connected"
            )

        return database.db["bookings"]






    @staticmethod
    async def create_booking(data):


        booking_id = "ELEC-" + ''.join(
            random.choices(
                string.ascii_uppercase + string.digits,
                k=6
            )
        )



        booking = {


            "booking_id": booking_id,


            "service_type": data.get(
                "service_type"
            ),



            "issue": data.get(
                "issue"
            ),



            "customer_name": data.get(
                "name"
            ),



            "phone": data.get(
                "phone"
            ),



            "address": data.get(
                "address"
            ),




            # NEW DATE + TIME FIELDS

            "appointment_date": data.get(
                "date"
            ),



            "appointment_time": data.get(
                "time"
            ),




            "status": "Confirmed"

        }




        await BookingService.collection().insert_one(
            booking
        )



        return booking_id








    @staticmethod
    async def cancel_booking(booking_id):


        result = await BookingService.collection().update_one(

            {
                "booking_id": booking_id
            },


            {

                "$set": {

                    "status": "Cancelled"

                }

            }

        )


        return result.modified_count > 0







    @staticmethod
    async def get_all_bookings():


        bookings = await BookingService.collection().find().to_list(100)



        for booking in bookings:

            booking["_id"] = str(
                booking["_id"]
            )



        return bookings








    @staticmethod
    async def dashboard_stats():


        col = BookingService.collection()



        return {


            "total": await col.count_documents({}),



            "confirmed": await col.count_documents(

                {
                    "status":"Confirmed"
                }

            ),




            "cancelled": await col.count_documents(

                {
                    "status":"Cancelled"
                }

            ),




            "completed": await col.count_documents(

                {
                    "status":"Completed"
                }

            )

        }