# Preset locations: name -> (lat, lon, elevation_m)
LOCATIONS = {
    "New York":   (40.7128,  -74.0060, 10.0),
    "London":     (51.5074,   -0.1278, 11.0),
    "Tokyo":      (35.6762,  139.6503, 40.0),
    "Berlin":     (52.5200,   13.4050, 34.0),
    "Hong Kong":  (22.3193,  114.1694, 15.0),
    "Equator":    ( 0.0000,    0.0000,  0.0),
    "North Pole": (90.0000,    0.0000,  0.0),
    "Sydney":     (-33.8688, 151.2093, 58.0),
}

key = str(idx).strip()

if key in LOCATIONS:
    lat, lon, elev = LOCATIONS[key]
else:
    # Fallback in case an integer index (0, 1, 2...) is sent instead
    values = list(LOCATIONS.values())
    try:
        lat, lon, elev = values[int(key) % len(values)]
    except Exception:
        lat, lon, elev = (0.0, 0.0, 0.0)