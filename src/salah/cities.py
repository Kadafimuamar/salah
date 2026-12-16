"""Built-in city table: fully offline location lookup.

Only a convenience: any coordinate works with --lat/--lon.
Each entry is (lat, lon, timezone, default method).
"""

CITIES = {
    "makkah": (21.4225, 39.8262, "Asia/Riyadh", "makkah"),
    "madinah": (24.4672, 39.6111, "Asia/Riyadh", "makkah"),
    "riyadh": (24.7136, 46.6753, "Asia/Riyadh", "makkah"),
    "jeddah": (21.4858, 39.1925, "Asia/Riyadh", "makkah"),
    "dammam": (26.4207, 50.0888, "Asia/Riyadh", "makkah"),
    "abha": (18.2164, 42.5053, "Asia/Riyadh", "makkah"),
    "cairo": (30.0444, 31.2357, "Africa/Cairo", "egypt"),
    "alexandria": (31.2001, 29.9187, "Africa/Cairo", "egypt"),
    "amman": (31.9539, 35.9106, "Asia/Amman", "mwl"),
    "dubai": (25.2048, 55.2708, "Asia/Dubai", "dubai"),
    "doha": (25.2854, 51.5310, "Asia/Qatar", "qatar"),
    "kuwait-city": (29.3759, 47.9774, "Asia/Kuwait", "kuwait"),
    "manama": (26.2285, 50.5860, "Asia/Bahrain", "kuwait"),
    "muscat": (23.5880, 58.3829, "Asia/Muscat", "mwl"),
    "istanbul": (41.0082, 28.9784, "Europe/Istanbul", "turkey"),
    "ankara": (39.9334, 32.8597, "Europe/Istanbul", "turkey"),
    "tehran": (35.6892, 51.3890, "Asia/Tehran", "tehran"),
    "karachi": (24.8607, 67.0011, "Asia/Karachi", "karachi"),
    "lahore": (31.5204, 74.3587, "Asia/Karachi", "karachi"),
    "islamabad": (33.6844, 73.0479, "Asia/Karachi", "karachi"),
    "dhaka": (23.8103, 90.4125, "Asia/Dhaka", "karachi"),
    "kuala-lumpur": (3.1390, 101.6869, "Asia/Kuala_Lumpur", "singapore"),
    "singapore": (1.3521, 103.8198, "Asia/Singapore", "singapore"),
    "jakarta": (-6.2088, 106.8456, "Asia/Jakarta", "singapore"),
    "london": (51.5074, -0.1278, "Europe/London", "mwl"),
    "paris": (48.8566, 2.3522, "Europe/Paris", "mwl"),
    "berlin": (52.5200, 13.4050, "Europe/Berlin", "mwl"),
    "new-york": (40.7128, -74.0060, "America/New_York", "isna"),
    "chicago": (41.8781, -87.6298, "America/Chicago", "isna"),
    "toronto": (43.6532, -79.3832, "America/Toronto", "isna"),
    "sydney": (-33.8688, 151.2093, "Australia/Sydney", "mwl"),
}
