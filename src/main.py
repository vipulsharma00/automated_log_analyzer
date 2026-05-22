import argparse
import logging
import sys
import os

# Ensure python can find our other files regardless of where we run this script from
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from utils import read_file_safely
from detector import parse_failed_login
from analyzer import BruteForceAnalyzer
from reporter import export_to_csv

# Terminal Colors for beautiful output
RED = '\033[91m'
GREEN = '\033[92m'
RESET = '\033[0m'

def main():
    # 1. Setup Argparse for professional Command Line Interface (CLI)
    parser = argparse.ArgumentParser(description="Automated SOC Log Analyzer (Brute-Force Detection)")
    parser.add_argument("log_file", help="Path to the server log file you want to analyze")
    parser.add_argument("--threshold", type=int, default=5, help="Failures allowed before alerting (default: 5)")
    args = parser.parse_args()

    print(f"{GREEN}[*] Starting Log Analysis on: {args.log_file}{RESET}")
    print(f"[*] Brute-Force Threshold set to: {args.threshold} failed attempts")

    # 2. Initialize our Analyzer (The Brain)
    analyzer = BruteForceAnalyzer(threshold=args.threshold)

    # 3. Stream the file using our memory-safe generator
    log_lines = read_file_safely(args.log_file)

    print("[*] Scanning logs...\n")
    
    # 4. Loop through every single line in the 10GB file (1 line at a time)
    line_count = 0
    for line in log_lines:
        line_count += 1
        
        # 5. The Detector looks for the Regex pattern
        parsed_data = parse_failed_login(line)
        
        # 6. If data is found, hand it to the Analyzer
        if parsed_data:
            alert_ip = analyzer.analyze(parsed_data)
            
            # If the analyzer returns an IP, it means it just crossed our threshold!
            if alert_ip:
                print(f"{RED}[CRITICAL ALERT] Brute-Force Attack Detected from IP: {alert_ip}{RESET}")

    # 7. Summarize and Export
    print(f"\n{GREEN}[*] Analysis Complete! Processed {line_count} lines.{RESET}")
    suspicious_ips = analyzer.get_summary()
    
    if suspicious_ips:
        print(f"[*] Found {len(suspicious_ips)} suspicious IP(s). Exporting forensic report...")
        # Pass the data to the Reporter to build the CSV
        # We will save it in the root reports folder
        reports_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "reports")
        export_to_csv(suspicious_ips, output_dir=reports_dir)
    else:
        print("[*] Network is secure. No brute-force attacks detected.")

if __name__ == "__main__":
    main()
