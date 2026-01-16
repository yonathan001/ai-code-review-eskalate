def average_valid_measurements(values):
    if not values:
        return 0
    
    total = 0
    count = 0
    
    for v in values:
        if v is not None:
            try:
                total += float(v)
                count += 1
            except (ValueError, TypeError):
                # Skip anything that can't be converted to a number
                continue
    
    # Return 0 if no valid measurements found
    return total / count if count > 0 else 0
