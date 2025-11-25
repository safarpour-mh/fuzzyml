import numpy as np
from fuzzyml.membership import triangular

# Input: temperature (in Celsius)
temp = np.linspace(0, 40, 100)

# Define membership functions
cold = triangular(temp, a=0, b=10, c=20)     # Cold: peaks at 10°C
warm = triangular(temp, a=15, b=25, c=35)    # Warm: peaks at 25°C
hot  = triangular(temp, a=30, b=40, c=50)    # Hot:  peaks at 40°C

# Use in your own inference engine
print("Membership at 22°C:")
print("Cold:", triangular(22, 0, 10, 20))
print("Warm:", triangular(22, 15, 25, 35))
print("Hot: ", triangular(22, 30, 40, 50))