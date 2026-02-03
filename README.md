🛡️ SentinelX – Cybersecurity Monitoring & Alert System

SentinelX is a cybersecurity monitoring system designed to detect suspicious activities, analyze system logs, and generate real-time security alerts. The project helps in identifying potential threats and provides actionable insights through an analytics dashboard.

🚀 Features

🔍 Real-time threat detection
📄 Log monitoring and analysis
🚨 Automated alert generation
📊 Analytics dashboard for security insights
🔐 Rule-based detection engine
📢 Telegram alert notifications


🧰 Tech Stack

Backend

Python
SQLite
REST APIs

Frontend

React.js
HTML
CSS
JavaScript


📁 Project Structure

SentinelX/
│
├── backend/
│   ├── main.py                # Entry point of backend server
│   ├── config.py              # Configuration settings (no secrets)
│   ├── database.py            # Database connection & setup
│   ├── rules.py               # Threat detection rules
│   ├── ingest.py              # Log/data ingestion module
│   ├── alerts.py              # Alert generation logic
│   ├── analytics.py           # Data analysis functions
│   ├── auth.py                # Authentication logic
│   ├── blocked.py             # Blocked IPs / actions
│   ├── logs.py                # Log management
│   ├── respond.py             # Automated response system
│   ├── telegram_notify.py     # Telegram alert integration
│   ├── requirements.txt       # Python dependencies
│   └── .env.example           # Example environment variables
│
├── frontend/
│   ├── package.json           # Frontend dependencies
│   ├── public/
│   │   ├── index.html
│   │   ├── favicon.ico
│   │   ├── manifest.json
│   │   └── robots.txt
│   │
│   └── src/
│       ├── components/
│       │   ├── Alerts.jsx
│       │   ├── Analytics.jsx
│       │   └── Blocked.jsx
│       │
│       ├── App.js
│       ├── index.js
│       └── styles.css
│
├── docs/
│   ├── architecture.png       # System architecture diagram
│   ├── database_schema.png    # DB schema diagram
│   └── project_report.pdf     # Major project report (optional)
│
├── .gitignore
├── README.md
└── LICENSE (optional)
