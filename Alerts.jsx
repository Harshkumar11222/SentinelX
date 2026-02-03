import React, { useEffect, useState } from "react";
import axios from "axios";

export default function Alerts() {
  const [alerts, setAlerts] = useState([]);

  useEffect(() => {
    axios.get("http://127.0.0.1:8000/api/alerts")
      .then((res) => setAlerts(res.data.alerts || []))
      .catch((err) => console.log(err));
  }, []);

  return (
    <div style={{ padding: 20 }}>
      <h2>🚨 Alerts</h2>

      <table border="1" cellPadding="10" style={{ width: "100%", marginTop: 10 }}>
        <thead>
          <tr>
            <th>Type</th>
            <th>IP</th>
            <th>Severity</th>
            <th>Evidence</th>
            <th>Time</th>
          </tr>
        </thead>
        <tbody>
          {alerts.map((a, i) => (
            <tr key={i}>
              <td>{a.type}</td>
              <td>{a.ip}</td>
              <td>{a.severity}</td>
              <td>{a.evidence}</td>
              <td>{a.timestamp}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
