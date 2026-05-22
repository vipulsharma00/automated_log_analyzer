from collections import defaultdict

class BruteForceAnalyzer:
    """
    This class is the 'brain' of our SOC tool.
    It keeps track of how many times each IP has failed to log in.
    """
    def __init__(self, threshold=5):
        # threshold is how many failures we allow before raising an alert
        self.threshold = threshold
        
        # defaultdict is a special dictionary. If we try to add a count 
        # to an IP we haven't seen before, it automatically starts at 0.
        self.failed_attempts = defaultdict(int)
        
    def analyze(self, parsed_data):
        """
        Takes the parsed dictionary from detector.py.
        Returns the IP if it triggers an alert, otherwise None.
        """
        if not parsed_data:
            return None
            
        ip = parsed_data.get("ip")
        if ip:
            # Increment the failure count for this specific IP
            self.failed_attempts[ip] += 1
            
            # If the count reaches exactly the threshold, we raise an alert.
            # We use '==' so we only alert the first time it crosses the threshold,
            # to avoid spamming the SOC analyst with 100 alerts for the same IP.
            if self.failed_attempts[ip] == self.threshold:
                return ip
                
        return None

    def get_summary(self):
        """
        Returns a dictionary of all suspicious IPs and their fail counts,
        so we can export it to CSV later.
        """
        suspicious_ips = {}
        for ip, count in self.failed_attempts.items():
            if count >= self.threshold:
                suspicious_ips[ip] = count
                
        return suspicious_ips
