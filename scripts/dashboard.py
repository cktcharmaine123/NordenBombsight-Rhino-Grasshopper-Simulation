# Force all inputs to float (handles strings or single-item lists from GH)
V, H, g, t, X, theta, pitch, vis, solved, f, decl = map(
    lambda x: float(x[0] if isinstance(x, (list, tuple)) else x),
    (V, H, g, t, X, theta, pitch, vis, solved, f, decl)
)

report = (
    "=== NORDEN BOMBSIGHT COMPUTER ===\n"
    f"Airspeed (V):             {V:7.1f} m/s\n"
    f"Release Height (H):       {H:7.1f} m\n"
    f"Local Gravity (g):        {g:7.3f} m/s2\n"
    f"Fall Time (t):            {t:7.2f} s\n"
    f"Forward Release Dist (X): {X:7.0f} m  ({X/1000.0:.2f} km)\n"
    f"Angle from Vertical:      {theta:7.2f} deg\n"
    f"True Pitch Down:          {pitch:7.2f} deg\n"
    f"Visual Tilt (Remapped):   {vis:7.2f} deg\n"
    f"Kangaroo Solved Angle:    {solved:7.2f} deg\n"
    f"Coriolis Parameter (f):   {f:9.3e} 1/s\n"
    f"Mag. Declination:         {decl:7.2f} deg\n"
)