import React, { useEffect, useState } from "react";
import axios from "axios";
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  PieChart,
  Pie,
  Legend,
} from "recharts";

const API_BASE = "http://127.0.0.1:8001/api";



export default function Analytics() {
  const [alerts, setAlerts] = useState([]);
  const [trend, setTrend] = useState([]);
  const [severityData, setSeverityData] = useState([]);

  useEffect(() => {
    fetchAlerts();
    const interval = setInterval(fetchAlerts, 5000);
    return () => clearInterval(interval);
  }, []);

  const fetchAlerts = async () => {
    try {
      const res = await axios.get(`${API_BASE}/alerts`);
      const list = res.data.alerts || [];
      setAlerts(list);

      // ✅ Trend data (last 8 points)
      const trendData = list
        .slice(0, 8)
        .reverse()
        .map((a, i) => ({
          name: `T${i + 1}`,
          count: i + 1,
        }));

      setTrend(trendData);

      // ✅ Severity Pie
      const high = list.filter((a) => a.severity === "HIGH").length;
      const med = list.filter((a) => a.severity === "MEDIUM").length;
      const low = list.filter((a) => a.severity === "LOW").length;

      setSeverityData([
        { name: "HIGH", value: high },
        { name: "MEDIUM", value: med },
        { name: "LOW", value: low },
      ]);
    } catch (err) {
      console.log("Analytics API error:", err.message);
    }
  };

  return (
    <div style={{ padding: 20 }}>
      <h2>📊 SentinelX Analytics</h2>

      {/* Stats */}
      <div style={{ display: "flex", gap: 20, marginTop: 20 }}>
        <div style={cardStyle}>
          <h3>Total Alerts</h3>
          <p style={numStyle}>{alerts.length}</p>
        </div>
        <div style={cardStyle}>
          <h3>High Severity</h3>
          <p style={numStyle}>
            {alerts.filter((a) => a.severity === "HIGH").length}
          </p>
        </div>
      </div>

      {/* Charts */}
      <div style={{ display: "flex", gap: 30, marginTop: 40 }}>
        {/* Trend Line */}
        <div style={{ width: "60%", height: 300 }}>
          <h3>📈 Alerts Trend</h3>
          <ResponsiveContainer width="100%" height="100%">
            <LineChart data={trend}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip />
              <Line type="monotone" dataKey="count" stroke="#00ff99" />
            </LineChart>
          </ResponsiveContainer>
        </div>

        {/* Severity Pie */}
        <div style={{ width: "40%", height: 300 }}>
          <h3>🟠 Severity Distribution</h3>
          <ResponsiveContainer width="100%" height="100%">
            <PieChart>
              <Pie data={severityData} dataKey="value" nameKey="name" label />
              <Legend />
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
}

const cardStyle = {
  background: "#111",
  color: "#fff",
  padding: 20,
  borderRadius: 12,
  width: 200,
  boxShadow: "0 0 10px rgba(0,255,150,0.3)",
};

const numStyle = { fontSize: 28, fontWeight: "bold", marginTop: 10 };
