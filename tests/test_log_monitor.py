import sys
import os

# Add parent directory to Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from log_monitor import parse_logs

def test_log_parsing(tmp_path):
    # Create a temporary log file
    log_file = tmp_path / "test.log"
    log_file.write_text(
        "12:00:00,START,JobA,PID=111\n"
        "12:04:30,END,JobA,PID=111\n"
        "12:05:00,START,JobB,PID=222\n"
        "12:16:05,END,JobB,PID=222\n"
    )

    results = parse_logs(log_file)

    assert len(results) == 2
    assert results[0]["status"] == "OK"
    assert results[1]["status"] == "ERROR"

