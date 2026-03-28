import math

# Sample Sales Data (6 weeks of EdiBrew Cup sales)
sales_history = [120, 190, 210, 250, 320, 410]

def calculate_forecast(data):
    """Simple Linear Trend Forecasting"""
    n = len(data)
    x = list(range(1, n + 1)) # Week numbers [1, 2, 3...]
    y = data
    
    # Calculate Sums for Linear Regression (y = mx + b)
    sum_x = sum(x)
    sum_y = sum(y)
    sum_xy = sum(i*j for i, j in zip(x, y))
    sum_x_sq = sum(i**2 for i in x)
    
    # Calculate Slope (m) - the growth rate
    m = (n * sum_xy - sum_x * sum_y) / (n * sum_x_sq - sum_x**2)
    
    # Forecast for the next week (Week 7)
    next_week = n + 1
    intercept = (sum_y - m * sum_x) / n
    prediction = m * next_week + intercept
    
    return round(prediction)

# Output for the Dashboard
projected_demand = calculate_forecast(sales_history)

print("--- 🚀 BRADDIX CORP. FORECAST ENGINE ---")
print(f"Current Sales Trend: +{projected_demand - sales_history[-1]} units/week")
print(f"Projected Demand for Next Week: {projected_demand} units")

# IE Logic: Reorder Point (ROP)
lead_time = 2 # weeks
safety_stock = 50
rop = (projected_demand * lead_time) + safety_stock
print(f"Suggested Reorder Point (ROP): {rop} units")