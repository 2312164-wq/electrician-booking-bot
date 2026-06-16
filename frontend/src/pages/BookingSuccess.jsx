import { useLocation } from "react-router-dom";

export default function BookingSuccess() {
  const { state } = useLocation();

  if (!state) return <div>No booking data</div>;

  return (
    <div className="min-h-screen flex items-center justify-center bg-slate-900 text-white">
      <div className="bg-slate-800 p-8 rounded-xl text-center">
        <h1 className="text-2xl text-green-400 mb-4">
          Booking Confirmed ✅
        </h1>

        <p>
          <b>Booking ID:</b> {state.booking_id}
        </p>

        <p>
          <b>Status:</b> {state.status}
        </p>
      </div>
    </div>
  );
}