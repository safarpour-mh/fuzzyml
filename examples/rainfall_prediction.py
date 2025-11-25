# examples/rainfall_prediction.py

"""
Example: Fuzzy-based rainfall likelihood estimation
using temperature and humidity as inputs.

This demo shows how fuzzy membership functions can model
linguistic rules like:
  "IF temperature is low AND humidity is high THEN rainfall is likely"
"""

import numpy as np
import matplotlib.pyplot as plt
from fuzzyml import triangular, trapezoidal

# -------------------------------
# 1. Define input ranges
# -------------------------------
temp_range = np.linspace(0, 40, 200)      # Temperature in °C
hum_range = np.linspace(0, 100, 200)      # Humidity in %

# -------------------------------
# 2. Define fuzzy membership functions
# -------------------------------

# Temperature: Cold, Mild, Hot
temp_cold  = triangular(temp_range, a=0,  b=10, c=20)
temp_mild  = triangular(temp_range, a=15, b=25, c=35)
temp_hot   = triangular(temp_range, a=30, b=40, c=50)

# Humidity: Dry, Moist, Wet
hum_dry    = triangular(hum_range, a=0,   b=30, c=60)
hum_moist  = triangular(hum_range, a=40,  b=60, c=80)
hum_wet    = triangular(hum_range, a=70,  b=90, c=100)

# Rainfall likelihood: Unlikely, Possible, Likely
# (We'll compute this based on rules)
# For now, just define output MFs for visualization
rain_unlikely = triangular(np.linspace(0, 1, 100), a=0.0, b=0.2, c=0.4)
rain_possible = triangular(np.linspace(0, 1, 100), a=0.3, b=0.5, c=0.7)
rain_likely   = triangular(np.linspace(0, 1, 100), a=0.6, b=0.8, c=1.0)

# -------------------------------
# 3. Example inference (manual rule evaluation)
# -------------------------------

def rainfall_likelihood(temp, humidity):
    """
    Estimate rainfall likelihood using simple fuzzy rules.
    
    Rules:
      R1: IF temp IS cold  AND hum IS wet   → rainfall IS likely
      R2: IF temp IS mild  AND hum IS wet   → rainfall IS possible
      R3: IF temp IS hot   AND hum IS dry   → rainfall IS unlikely
    """
    # Get membership degrees
    mu_temp_cold = triangular(temp, 0, 10, 20)
    mu_temp_mild = triangular(temp, 15, 25, 35)
    mu_temp_hot  = triangular(temp, 30, 40, 50)
    
    mu_hum_wet   = triangular(humidity, 70, 90, 100)
    mu_hum_dry   = triangular(humidity, 0, 30, 60)
    
    # Apply rules (using MIN for AND, MAX for aggregation)
    rule1 = min(mu_temp_cold, mu_hum_wet)   # likely
    rule2 = min(mu_temp_mild, mu_hum_wet)   # possible
    rule3 = min(mu_temp_hot,  mu_hum_dry)   # unlikely
    
    # Simple defuzzification: weighted average of rule outputs
    # Assume output centroids: unlikely=0.2, possible=0.5, likely=0.85
    numerator = rule1 * 0.85 + rule2 * 0.5 + rule3 * 0.2
    denominator = rule1 + rule2 + rule3
    
    if denominator == 0:
        return 0.0
    return numerator / denominator

# -------------------------------
# 4. Test with real values
# -------------------------------
test_cases = [
    (5, 85),   # cold + wet → likely rain
    (25, 80),  # mild + wet → possible rain
    (35, 20),  # hot + dry → unlikely rain
]

print("🌧️  Fuzzy Rainfall Likelihood Estimator")
print("-" * 45)
for temp, hum in test_cases:
    likelihood = rainfall_likelihood(temp, hum)
    print(f"Temp: {temp:2.0f}°C, Hum: {hum:3.0f}% → Rain likelihood: {likelihood:.2f}")

# -------------------------------
# 5. (Optional) Plot membership functions
# -------------------------------
if __name__ == "__main__" and "plt" in globals():
    plt.figure(figsize=(12, 4))

    plt.subplot(1, 2, 1)
    plt.plot(temp_range, temp_cold, label="Cold")
    plt.plot(temp_range, temp_mild, label="Mild")
    plt.plot(temp_range, temp_hot, label="Hot")
    plt.title("Temperature Membership Functions")
    plt.xlabel("Temperature (°C)")
    plt.ylabel("Membership")
    plt.legend()
    plt.grid(True)

    plt.subplot(1, 2, 2)
    plt.plot(hum_range, hum_dry, label="Dry")
    plt.plot(hum_range, hum_moist, label="Moist")
    plt.plot(hum_range, hum_wet, label="Wet")
    plt.title("Humidity Membership Functions")
    plt.xlabel("Humidity (%)")
    plt.ylabel("Membership")
    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.savefig("fuzzy_membership_demo.png", dpi=150)
    plt.show()