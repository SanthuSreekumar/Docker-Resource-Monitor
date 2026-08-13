from flask import Flask, render_template
import psycopg2
import time
import shutil

app = Flask(__name__)


# Connect to PostgreSQL
def get_db_connection():
    return psycopg2.connect(
        host="db",
        database="resource_monitor",
        user="admin",
        password="password"
    )


# Get CPU usage from Linux
def get_cpu_usage():
    with open("/proc/stat", "r") as file:
        first = file.readline().split()

    idle1 = int(first[4])

    total1 = 0
    for value in first[1:]:
        total1 += int(value)

    time.sleep(1)

    with open("/proc/stat", "r") as file:
        second = file.readline().split()

    idle2 = int(second[4])

    total2 = 0
    for value in second[1:]:
        total2 += int(value)

    idle_diff = idle2 - idle1
    total_diff = total2 - total1

    if total_diff == 0:
        return 0

    work = total_diff - idle_diff
    cpu_usage = 100 * (work / total_diff)

    return round(cpu_usage, 2)


# Get RAM usage from Linux
def get_ram_usage():
    mem_info = {}

    with open("/proc/meminfo", "r") as file:
        for line in file:
            parts = line.split(":")
            key = parts[0]
            value = parts[1].strip().split()[0]
            mem_info[key] = int(value)

    total_ram = mem_info["MemTotal"]
    available_ram = mem_info["MemAvailable"]

    used_ram = total_ram - available_ram
    ram_usage = (used_ram / total_ram) * 100

    total_ram_gb = total_ram / (1024 * 1024)
    used_ram_gb = used_ram / (1024 * 1024)

    return round(ram_usage, 2), round(total_ram_gb, 2), round(used_ram_gb, 2)


# Get disk usage
def get_disk_usage():
    total, used, _ = shutil.disk_usage("/")

    disk_usage = (used / total) * 100

    return round(disk_usage, 2)


# Collect metrics and store them in PostgreSQL
def collect_metrics():
    cpu = get_cpu_usage()
    ram, total_ram_gb, used_ram_gb = get_ram_usage()
    disk = get_disk_usage()

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO system_metrics
        (cpu_usage, ram_usage, disk_usage)
        VALUES (%s, %s, %s);
        """,
        (cpu, ram, disk)
    )

    conn.commit()

    cursor.close()
    conn.close()


# Dashboard
@app.route("/")
def home():
    try:
        # Collect a fresh reading
        collect_metrics()

        conn = get_db_connection()
        cursor = conn.cursor()

        # Get latest reading
        cursor.execute("""
            SELECT cpu_usage, ram_usage, disk_usage, timestamp
            FROM system_metrics
            ORDER BY id DESC
            LIMIT 1;
        """)

        result = cursor.fetchone()

        # Get last 5 readings
        cursor.execute("""
            SELECT cpu_usage, ram_usage, disk_usage, timestamp
            FROM system_metrics
            ORDER BY id DESC
            LIMIT 5;
        """)

        history = cursor.fetchall()

        cursor.close()
        conn.close()

        if result is None:
            return "No metrics available."

        cpu, ram, disk, timestamp = result

        # Decide status
        def get_status(value):
            if value < 50:
                return "SAFE"
            elif value < 80:
                return "HIGH"
            else:
                return "CRITICAL"

        return render_template(
            "index.html",
            cpu=cpu,
            ram=ram,
            disk=disk,
            timestamp=timestamp,
            cpu_status=get_status(cpu),
            ram_status=get_status(ram),
            disk_status=get_status(disk),
            history=history
        )

    except Exception as e:
        return f"Failed to load dashboard: {e}"


# Start Flask
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
