import psutil
import time
import tkinter as tk
import smtplib
from email.message import EmailMessage

# ====================== CONFIG ======================
CPU_LIMIT = 80
RAM_LIMIT = 80

EMAIL_SENDER = "tabishansari1975@gmail.com"       # 🔴 change
EMAIL_PASSWORD = "vava ortg bwbw hrvi"      # 🔴 change
EMAIL_RECEIVER = "tabisahmad724@gmail.com"     # 🔴 change

REFRESH_TIME = 3000  # milliseconds (3 sec)
# ===================================================

alert_sent = False   # to avoid spam emails


def send_email_alert(cpu, ram):
    msg = EmailMessage()
    msg["From"] = EMAIL_SENDER
    msg["To"] = EMAIL_RECEIVER
    msg["Subject"] = "🚨 System Resource Alert"
    msg.set_content(
        f"High system usage detected!\n\nCPU Usage: {cpu}%\nRAM Usage: {ram}%"
    )

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(EMAIL_SENDER, EMAIL_PASSWORD)
            server.send_message(msg)
        print("🚨 Email alert sent")
    except Exception as e:
        print("Email failed:", e)


def update_stats():
    global alert_sent

    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory().percent
    disk = psutil.disk_usage('/').percent

    cpu_label.config(text=f"CPU Usage : {cpu}%")
    ram_label.config(text=f"RAM Usage : {ram}%")
    disk_label.config(text=f"Disk Usage: {disk}%")

    # ---- CPU color + alert ----
    if cpu > CPU_LIMIT:
        cpu_label.config(fg="red")
    else:
        cpu_label.config(fg="green")

    # ---- RAM color + alert ----
    if ram > RAM_LIMIT:
        ram_label.config(fg="red")
    else:
        ram_label.config(fg="green")

    # ---- Email alert (only once per high state) ----
    if (cpu > CPU_LIMIT or ram > RAM_LIMIT) and not alert_sent:
        send_email_alert(cpu, ram)
        alert_sent = True

    if cpu < CPU_LIMIT and ram < RAM_LIMIT:
        alert_sent = False   # reset when normal

    root.after(REFRESH_TIME, update_stats)


# ====================== GUI ======================
root = tk.Tk()
root.title("🖥 System Resource Monitor")
root.geometry("320x220")
root.resizable(False, False)

title = tk.Label(root, text="System Resource Monitor",
                 font=("Arial", 14, "bold"))
title.pack(pady=10)

cpu_label = tk.Label(root, text="", font=("Arial", 12))
cpu_label.pack(pady=5)

ram_label = tk.Label(root, text="", font=("Arial", 12))
ram_label.pack(pady=5)

disk_label = tk.Label(root, text="", font=("Arial", 12))
disk_label.pack(pady=5)

note = tk.Label(root, text="⚠ Red = Above 80%",
                font=("Arial", 9))
note.pack(pady=5)

update_stats()
root.mainloop()

# =========================================================
# 🧠 SYSTEM RESOURCE MONITOR (GUI + EMAIL ALERT)
# ===================== REVISION NOTES =====================
#
# 🎯 PROJECT PURPOSE
# ---------------------------------------------------------
# - Monitor CPU, RAM, Disk usage in real time
# - Show live data in GUI window (Tkinter)
# - Send EMAIL alert if CPU or RAM > threshold (80%)
# - Auto refresh every few seconds
#
# ---------------------------------------------------------
# 📦 MODULES USED
# ---------------------------------------------------------
# psutil  → system resource information (CPU, RAM, Disk)
# tkinter → GUI window
# smtplib → send email using SMTP
# email.message → create email content
#
# ---------------------------------------------------------
# ⚙ CONFIG VARIABLES
# ---------------------------------------------------------
# CPU_LIMIT / RAM_LIMIT
# → threshold for alert (e.g., 80%)
#
# EMAIL_SENDER
# → Gmail ID sending alert
#
# EMAIL_PASSWORD
# → Gmail APP PASSWORD (not normal password)
#
# EMAIL_RECEIVER
# → Email address to receive alert
#
# REFRESH_TIME
# → GUI refresh interval (milliseconds)
#
# ---------------------------------------------------------
# 🚨 EMAIL ALERT LOGIC
# ---------------------------------------------------------
# send_email_alert(cpu, ram)
# - Creates email message
# - Connects to Gmail SMTP server
# - Logs in using app password
# - Sends alert email
#
# Uses flag:
# alert_sent = False
# → Prevents sending multiple emails repeatedly
#
# Email is sent ONLY ONCE
# - When usage crosses limit
# - Resets when usage becomes normal
#
# ---------------------------------------------------------
# 📊 update_stats() FUNCTION
# ---------------------------------------------------------
# - Gets CPU usage using psutil.cpu_percent()
# - Gets RAM usage using psutil.virtual_memory()
# - Gets Disk usage using psutil.disk_usage('/')
#
# - Updates GUI labels with live data
# - Changes text color:
#     Green → Normal
#     Red   → Above threshold
#
# - Triggers email alert if limits crossed
#
# ---------------------------------------------------------
# 🖥 GUI DESIGN (Tkinter)
# ---------------------------------------------------------
# root = tk.Tk()
# → Creates main application window
#
# Labels used:
# - CPU usage label
# - RAM usage label
# - Disk usage label
#
# root.after()
# → Calls update_stats() repeatedly (auto refresh)
#
# root.mainloop()
# → Keeps GUI window running
#
# ---------------------------------------------------------
# 🛑 EXIT BEHAVIOR
# ---------------------------------------------------------
# - Closing GUI window stops program
# - No crash or forced stop
#
# ---------------------------------------------------------
# 🧠 IMPORTANT CONCEPTS LEARNED
# ---------------------------------------------------------
# ✔ Real-time monitoring
# ✔ GUI programming
# ✔ Email automation
# ✔ Threshold-based alerts
# ✔ OS-level programming
#
# ---------------------------------------------------------
# ✅ REAL-WORLD USE CASES
# ---------------------------------------------------------
# - Laptop performance monitoring
# - Server health alerts
# - Background system automation
# - DevOps basic monitoring tool
#
# LEVEL: INTERMEDIATE → ADVANCED PYTHON AUTOMATION
# =========================================================

