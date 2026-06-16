import { useEffect, useState } from "react";
import api from "../services/api";

export default function AdminDashboard() {
  const [stats, setStats] = useState({
    total: 0,
    confirmed: 0,
    cancelled: 0,
    completed: 0,
    pending: 0,
  });

  const fetchStats = async () => {
    const res = await api.get("/dashboard/stats");
    setStats(res.data);
  };

  useEffect(() => {
    fetchStats();
  }, []);

  return (
    <div className="min-h-screen bg-slate-900 text-white p-8">
      <h1 className="text-4xl font-bold mb-6">Admin Dashboard</h1>

      <div className="grid grid-cols-5 gap-4">
        <Card title="Total" value={stats.total} />
        <Card title="Confirmed" value={stats.confirmed} />
        <Card title="Cancelled" value={stats.cancelled} />
        <Card title="Completed" value={stats.completed} />
        <Card title="Pending" value={stats.pending} />
      </div>
    </div>
  );
}

function Card({ title, value }) {
  return (
    <div className="bg-slate-800 p-5 rounded-xl text-center">
      <h2>{title}</h2>
      <p className="text-3xl font-bold">{value}</p>
    </div>
  );
}