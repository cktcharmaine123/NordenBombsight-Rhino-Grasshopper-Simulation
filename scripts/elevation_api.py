import json
import urllib.request

elev = float(fallback_elev)

if use_live:
    try:
        url = f"https://api.opentopodata.org/v1/srtm90m?locations={lat:.4f},{lon:.4f}"
        req = urllib.request.Request(url, headers={"User-Agent": "GrasshopperBombsightSim/1.0"})
        with urllib.request.urlopen(req, timeout=3.0) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            val = data["results"][0]["elevation"]
            if val is not None:
                elev = float(val)
    except Exception:
        # Offline / timeout / rate-limit → keep fallback_elev
        elev = float(fallback_elev)