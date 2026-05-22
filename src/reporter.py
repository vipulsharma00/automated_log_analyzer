import csv
import os
import logging
from datetime import datetime

def export_to_csv(suspicious_ips, output_dir="reports"):
    """
    Takes a dictionary of suspicious IPs and saves them to a CSV file.
    CSV files are the industry standard for sharing data between security tools.
    """
    if not suspicious_ips:
        logging.info("No suspicious IPs found. Skipping CSV generation.")
        return

    # 1. Create the reports folder if it doesn't exist yet
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # 2. Create a dynamic filename using the current date and time
    # Example: bruteforce_report_20231024_153000.csv
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"bruteforce_report_{timestamp}.csv"
    filepath = os.path.join(output_dir, filename)

    try:
        # 3. Open the file in 'write' mode ('w'). 
        # newline='' prevents random blank lines in Windows CSVs.
        with open(filepath, 'w', newline='', encoding='utf-8') as csvfile:
            # Define our column headers
            fieldnames = ['IP_Address', 'Failed_Attempts', 'Recommended_Action']
            
            # DictWriter is a built-in Python tool that makes writing CSVs easy
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

            # Write the top header row
            writer.writeheader()

            # 4. Loop through our dictionary and write each IP as a row
            for ip, count in suspicious_ips.items():
                writer.writerow({
                    'IP_Address': ip,
                    'Failed_Attempts': count,
                    'Recommended_Action': 'Block on Firewall'
                })
                
        logging.info(f"Success! Report generated securely at: {filepath}")
        
    except Exception as e:
        logging.error(f"Failed to write CSV report. Error: {e}")
