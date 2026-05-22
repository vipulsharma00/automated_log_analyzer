import time
import random
from datetime import datetime

print("[!] Initiating Simulated Brute-Force Attack...")
print("Press Ctrl+C to stop the attack.\n")

# The file we will attack
log_file = "sample_logs/live_attack.log"

# Clear the file first
with open(log_file, "w") as f:
    f.write("")

try:
    # Open file in 'append' mode
    with open(log_file, "a") as f:
        while True:
            # Generate a realistic timestamp
            now = datetime.now().strftime("%b %d %H:%M:%S")
            
            # Randomly pick an attacker IP
            attacker_ip = random.choice(["192.168.1.100", "10.0.0.99", "203.0.113.42"])
            
            # Create the fake Linux SSH log line
            log_line = f"{now} server1 sshd[12345]: Failed password for admin from {attacker_ip} port 22 ssh2\n"
            
            # Write it to the file immediately
            f.write(log_line)
            f.flush()
            
            print(f"[+] Attacking: Sent failed password attempt from {attacker_ip}")
            
            # Wait 1 second before attacking again
            time.sleep(1)
except KeyboardInterrupt:
    print("\n[!] Attack Stopped by User.")
