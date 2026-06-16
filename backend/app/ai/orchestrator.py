import re

from app.ai.faq_agent import FAQAgent
from app.ai.booking_agent import (
    is_booking_intent,
    is_cancel_intent,
    detect_service_type
)

from app.ai.booking_session import BookingSession
from app.ai.state import ChatState
from app.services.booking_service import BookingService



class Orchestrator:


    @staticmethod
    async def process(session_id, message, history):


        msg = message.lower().strip()


        # Load memory

        session = await BookingSession.get_session(session_id)

        state = await ChatState.get(session_id)



        # =========================
        # CANCEL FLOW
        # =========================


        if is_cancel_intent(msg):


            await ChatState.set(
                session_id,
                {
                    "action":"cancel"
                }
            )


            return (
                "Sure 👍\n"
                "Please provide your Booking ID."
            )




        # =========================
        # RECEIVE BOOKING ID
        # =========================


        if state and state.get("action") == "cancel":


            booking_id = message.strip().upper()


            if not re.match(
                r"^ELEC-[A-Z0-9]+$",
                booking_id
            ):

                return (
                    "❌ Invalid Booking ID.\n"
                    "Example: ELEC-ABC123"
                )



            success = await BookingService.cancel_booking(
                booking_id
            )



            await ChatState.delete(
                session_id
            )



            if success:


                return f"""

✅ Booking Cancelled Successfully


Booking ID:
{booking_id}


Status:
Cancelled

"""



            return "❌ Booking not found."






        # =========================
        # START BOOKING
        # =========================


        if not session and is_booking_intent(msg):


            service_type = detect_service_type(msg)



            await BookingSession.create_session(
                session_id,
                {

                    "step":"issue",

                    "service_type":service_type

                }
            )



            return (

                "Thank you for contacting us 👍\n\n"

                "What electrical issue are you facing?"

            )







        # =========================
        # ACTIVE BOOKING
        # =========================


        if session:


            step = session.get("step")




            # ISSUE

            if step == "issue":


                await BookingSession.update_session(
                    session_id,
                    {

                        "issue":message,

                        "step":"name"

                    }
                )


                return (
                    "Great 👍\n"
                    "Please provide your full name."
                )





            # NAME

            if step == "name":


                await BookingSession.update_session(
                    session_id,
                    {

                        "name":message,

                        "step":"phone"

                    }
                )


                return (
                    "Please provide your phone number."
                )






            # PHONE

            if step == "phone":


                if not message.isdigit():


                    return (
                        "❌ Please enter a valid phone number."
                    )



                await BookingSession.update_session(
                    session_id,
                    {

                        "phone":message,

                        "step":"address"

                    }
                )



                return (
                    "Please provide your address."
                )







            # ADDRESS

            if step == "address":


                await BookingSession.update_session(
                    session_id,
                    {

                        "address":message,

                        "step":"date"

                    }
                )


                return (
                    "📅 Please select your preferred date."
                )








            # DATE

            if step == "date":


                await BookingSession.update_session(
                    session_id,
                    {

                        "date":message,

                        "step":"time"

                    }
                )


                return (
                    "⏰ Please select your preferred time."
                )









            # TIME

            if step == "time":



                await BookingSession.update_session(
                    session_id,
                    {

                        "time":message,

                        "step":"confirm"

                    }
                )



                updated = await BookingSession.get_session(
                    session_id
                )



                return f"""

📋 Booking Summary


Service:
{updated.get('service_type')}


Issue:
{updated.get('issue')}


Name:
{updated.get('name')}


Phone:
{updated.get('phone')}


Address:
{updated.get('address')}


Date:
{updated.get('date')}


Time:
{updated.get('time')}



Reply YES to confirm

"""







            # CONFIRM

            if step == "confirm":



                if "yes" in msg:



                    booking_id = await BookingService.create_booking(
                        session
                    )



                    await BookingSession.delete_session(
                        session_id
                    )



                    await ChatState.delete(
                        session_id
                    )



                    return f"""

✅ Booking Confirmed Successfully


Booking ID:
{booking_id}


Status:
Confirmed


Our electrician will contact you soon.

"""




                await BookingSession.delete_session(
                    session_id
                )


                return (
                    "❌ Booking cancelled."
                )






        # =========================
        # AI FALLBACK
        # =========================


        return await FAQAgent.chat(history)