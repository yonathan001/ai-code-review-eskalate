def count_valid_emails(emails):
    if not emails:
        return 0
    
    count = 0
    
    for email in emails:
        # Skip None values and non-string types
        if not isinstance(email, str):
            continue
            
        # Check for @ symbol and split to validate structure
        if "@" in email:
            parts = email.split("@")
            # Valid email needs exactly one @ with text on both sides
            if len(parts) == 2 and parts[0] and parts[1]:
                count += 1
    
    return count
