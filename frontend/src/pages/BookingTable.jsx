import { useEffect, useState } from "react";
import api from "../services/api";
import BookingCard from "../components/BookingCard";

export default function BookingTable() {
  const [bookings, setBookings] = useState([]);

  const fetchBookings = async () => {
    const res = await api.get("/bookings");
    setBookings(res.data);
  };

  useEffect(() => {
    fetchBookings();
  }, []);

  return (
    <div className="min-h-screen bg-slate-900 p-6 text-white">
      <h1 className="text-3xl mb-5">All Bookings</h1>

      {bookings.map((b) => (
        <BookingCard
          key={b.booking_id}
          booking={b}
          refresh={fetchBookings}
        />
      ))}
    </div>
  );
}