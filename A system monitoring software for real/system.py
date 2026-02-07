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
# 📊 REAL-TIME SYSTEM RESOURCE MONITOR — REVISION NOTES
# =========================================================
#
# 🎯 PURPOSE:
# - Monitor CPU, RAM, and Disk usage
# - Display live stats in terminal
# - Refresh every few seconds
#
# ---------------------------------------------------------
# 📦 MODULES USED
# ---------------------------------------------------------
# psutil → system resource information
# time   → delay between updates
# os     → clear terminal screen
#
# ---------------------------------------------------------
# 🧠 MAIN FEATURES
# ---------------------------------------------------------
# ✔ Live monitoring
# ✔ Auto refresh
# ✔ Terminal dashboard
# ✔ Safe exit using Ctrl + C
#
# ---------------------------------------------------------
# 🖥 CLEAR SCREEN FUNCTION
# ---------------------------------------------------------
# os.system('cls')   → Windows
# os.system('clear')→ Linux/Mac
#
# ---------------------------------------------------------
# 📊 SYSTEM STATS
# ---------------------------------------------------------
# psutil.cpu_percent(interval=1)
# psutil.virtual_memory()
# psutil.disk_usage('/')
#
# ---------------------------------------------------------
# 🔄 LOOP LOGIC
# ---------------------------------------------------------
# while True:
#   - Clear screen
#   - Show stats
#   - Sleep for 3 seconds
#
# ---------------------------------------------------------
# ⛔ EXIT HANDLING
# ---------------------------------------------------------
# KeyboardInterrupt (Ctrl + C)
#
# ---------------------------------------------------------
# ✅ USE CASES
# ---------------------------------------------------------
# - System health monitoring
# - Server monitoring
# - Learning OS-level Python
#
# LEVEL: Intermediate Automation Project
# =========================================================
