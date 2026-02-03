import React, { useEffect, useState } from "react";
import axios from "axios";

export default function Blocked() {
  const [blocked, setBlocked] = useState([]);

  useEffect(() => {
    axios.get("http://127.0.0.1:8000/api/blocked")
      .then((res) => setBlocked(res.data.blocked_ips || []))
      .catch((err) => console.log(err));
  }, []);

  return (
    <div style={{ padding: 20 }}>
      <h2>⛔ Blocked IPs</h2>

      <table border="1" cellPadding="10" style={{ width: "100%", marginTop: 10 }}>
        <thead>
          <tr>
            <th>IP</th>
            <th>Reason</th>
            <th>Mode</th>
            <th>Time</th>
          </tr>
        </thead>
        <tbody>
          {blocked.map((b, i) => (
            <tr key={i}>
              <td>{b.ip}</td>
              <td>{b.reason}</td>
              <td>{b.mode}</td>
              <td>{b.timestamp}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
