def calculate_average_order_value(orders):
    # Handle empty list to avoid division by zero
    if not orders:
        return 0
    
    total = 0
    count = 0
    
    for order in orders:
        # Only include non-cancelled orders in the calculation
        if order["status"] != "cancelled":
            total += order["amount"]
            count += 1
    
    # Avoid division by zero if all orders were cancelled
    return total / count if count > 0 else 0
