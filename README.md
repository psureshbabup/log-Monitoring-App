# Log Monitoring Application

## 📌 Overview
This application parses a CSV log file (`logs.log`) and calculates how long each job ran based on its START and END timestamps.  
It generates alerts if a job exceeds time thresholds:

- ⚠️ **Warning** → Job duration > 5 minutes  
- ❌ **Error** → Job duration > 10 minutes  

The results are shown in the terminal and also saved to `report.log`.

---

## 🛠️ Project Structure
log-monitoring-app/
├── logs.log # Sample log file
├── log_monitor.py # Main application
├── README.md # Project documentation
└── tests/
└── test_log_monitor.py # Unit tests

