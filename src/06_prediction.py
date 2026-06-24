import pandas as pd

# Example predicted demand
predicted_demand = 5000000  # 50 lakhs

# Safety Buffer
buffer_percent = 15

recommended_refill = predicted_demand * (
    1 + buffer_percent / 100
)

print("Predicted Demand:", predicted_demand)
print("Recommended Refill:", round(recommended_refill))