# r: pygeomag
from pygeomag import GeoMag

# Convert elevation from meters to kilometers (pygeomag uses km)
alt_km = alt_m / 1000.0

# GeoMag defaults to bundled WMM coefficients (offline)
gm = GeoMag()
result = gm.calculate(glat=lat, glon=lon, alt=alt_km, time=year)

# Magnetic declination in degrees
decl = result.d