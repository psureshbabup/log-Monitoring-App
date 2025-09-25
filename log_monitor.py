import csv
from datetime import datetime, timedelta

TIME_FORMAT = "%H:%M:%S"

def parse_logs(filename):
    jobs = {}
    results = []

    with open(filename, newline="") as f:
        reader = csv.reader(f)
        for row in reader:
            # Skip empty or malformed rows
            if not row or len(row) < 4:
                continue

            timestamp_str, event, job_name, pid_field = [col.strip() for col in row]
            pid = pid_field.split("=")[-1]
            timestamp = datetime.strptime(timestamp_str, TIME_FORMAT)

            if event == "START":
                jobs[pid] = {"job": job_name, "start": timestamp}
            elif event == "END" and pid in jobs:
                start_time = jobs[pid]["start"]
                duration = timestamp - start_time

                status = "OK"
                if duration > timedelta(minutes=10):
                    status = "ERROR"
                elif duration > timedelta(minutes=5):
                    status = "WARNING"

                results.append({
                    "pid": pid,
                    "job": job_name,
                    "start": start_time,
                    "end": timestamp,
                    "duration": duration,
                    "status": status
                })

                del jobs[pid]

    return results
