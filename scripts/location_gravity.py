import math

# WGS84 Somigliana normal gravity at sea level (m/s^2)
phi = math.radians(lat)
sin2 = math.sin(phi) ** 2

g0 = 9.7803253359 * (1 + 0.00193185265241 * sin2) / math.sqrt(1 - 0.00669437999013 * sin2)

# Free-air altitude correction (approx -3.086e-6 m/s^2 per meter of elevation)
g = g0 - (3.086e-6 * alt_m)