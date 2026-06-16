import api from "../services/api";

export default function BookingCard({ booking, refresh }) {

  const cancelBooking = async () => {
    await api.post(`/booking/${booking.booking_id}/cancel`);
    refresh();
  };

  const color = {
    Confirmed: "text-green-400",
    Cancelled: "text-red-400",
    Completed: "text-blue-400",
    Pending: "text-yellow-400",
  };

  return (
    <div className="bg-slate-800 p-4 rounded-xl mb-3 text-white">
      <p><b>ID:</b> {booking.booking_id}</p>
      <p><b>Issue:</b> {booking.issue}</p>
      <p><b>Phone:</b> {booking.phone}</p>

      <p className={color[booking.status]}>
        <b>Status:</b> {booking.status}
      </p>

      {booking.status !== "Cancelled" && (
        <button
          onClick={cancelBooking}
          className="mt-2 bg-red-500 px-3 py-1 rounded"
        >
          Cancel
        </button>
      )}
    </div>
  );
}