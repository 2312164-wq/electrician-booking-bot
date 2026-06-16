from fastapi import APIRouter

from app.services.booking_service import BookingService


router = APIRouter()



# ==========================
# GET ALL BOOKINGS
# ==========================

@router.get("/bookings")
async def get_bookings():

    bookings = await BookingService.get_all_bookings()

    return bookings



# ==========================
# DASHBOARD STATS
# ==========================

@router.get("/dashboard/stats")
async def dashboard_stats():

    stats = await BookingService.dashboard_stats()

    return stats



# ==========================
# CANCEL BOOKING
# ==========================

@router.post("/booking/{booking_id}/cancel")
async def cancel_booking(
    booking_id: str
):

    success = await BookingService.cancel_booking(
        booking_id
    )


    if success:

        return {
            "message": "Booking Cancelled",
            "booking_id": booking_id,
            "status": "Cancelled"
        }


    return {
        "message": "Booking not found"
    }