# monitor.py

# Step 1: Import the necessary libraries
# 'psutil' is for fetching system information (CPU, RAM)
# 'time' is for pausing our script so it doesn't run too fast
import psutil
import time

# Step 2: Create an infinite loop to run the monitoring continuously
while True:
    try:
        # Step 3: Get CPU and RAM usage
        # psutil.cpu_percent(interval=1) gets the CPU usage over 1 second.
        # psutil.virtual_memory().percent gets the current RAM usage percentage.
        cpu_usage = psutil.cpu_percent(interval=1)
        ram_usage = psutil.virtual_memory().percent

        # Step 4: Display the information in a clean, formatted way
        # We use an f-string (the 'f' before the quotes) to easily insert our variables.
        print(f"CPU Usage: {cpu_usage}% | RAM Usage: {ram_usage}%")

        # Step 5: Implement the "Threshold-Based Alerting"
        # This is a key feature for your resume.
        # If the CPU usage is over 80%, we print a warning message.
        if cpu_usage > 80:
            print("!!! ALERT: High CPU Usage Detected! !!!")

        # Step 6: Pause the script for a few seconds before the next check
        # This prevents our script from using too much CPU itself.
        time.sleep(5)

    # Step 7: Add a way to gracefully exit the script
    # Pressing Ctrl+C in the terminal will stop the loop without an ugly error.
    except KeyboardInterrupt:
        print("\nMonitoring stopped by user.")
        break
