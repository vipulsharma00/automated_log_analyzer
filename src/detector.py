import re

def parse_failed_login(line):
    """
    Parses a single log line to check if it's a failed login attempt.
    If it is, it extracts the username and IP address using Regular Expressions.
    """
    # ---------------------------------------------------------
    # EXPLANATION OF THE REGEX PATTERN:
    # r"..." means it's a raw string (good for regex).
    # (?:invalid user )? -> The '(?:...)' means look for this but don't capture it.
    #                       The '?' means it might or might not be there.
    # (\S+)              -> '\S' means non-whitespace. '+' means 1 or more.
    #                       This captures the username (Group 1).
    # (\S+)              -> This captures the IP address (Group 2).
    # ---------------------------------------------------------
    pattern = r"Failed password for (?:invalid user )?(\S+) from (\S+)"
    
    # re.search scans the line looking for our pattern
    match = re.search(pattern, line)
    
    if match:
        # If a match is found, extract the captured groups
        username = match.group(1)
        ip_address = match.group(2)
        
        # Return a dictionary with the extracted data
        return {
            "username": username,
            "ip": ip_address
        }
    
    # If the line doesn't contain a failed password, return None
    return None
