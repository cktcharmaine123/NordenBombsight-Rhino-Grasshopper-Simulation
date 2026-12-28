import math

# Earth angular velocity (rad/s)
omega = 7.2921159e-5

# Coriolis parameter f = 2 * omega * sin(latitude)
f = 2.0 * omega * math.sin(math.radians(lat))