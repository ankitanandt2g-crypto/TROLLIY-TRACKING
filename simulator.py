import time
import math
import requests

URL = "http://localhost:8000/api/telemetry"

# Same paths as React ZONE_PATHS
ZONE_PATHS = {
    "Loading":  [70, 90, 430, 90, 430, 330, 70, 330, 70, 90],
    "QC":       [620, 140, 980, 140, 980, 380, 620, 380, 620, 140],
    "Dispatch": [1120, 540, 1480, 540, 1480, 780, 1120, 780, 1120, 540],
}

def pairs(points):
    return list(zip(points[0::2], points[1::2]))

def lerp(a, b, t):
    return a + (b - a) * t

def walk_path(zone_name, trolley_id, speed=0.8, step=5):
    pts = pairs(ZONE_PATHS[zone_name])

    for i in range(len(pts) - 1):
        ax, ay = pts[i]
        bx, by = pts[i + 1]

        seg_len = math.hypot(bx - ax, by - ay)
        steps = max(2, int(seg_len / step))

        for k in range(steps):
            t = k / (steps - 1)
            x = lerp(ax, bx, t)
            y = lerp(ay, by, t)

            payload = {
                "id": trolley_id,
                "x": round(x, 1),
                "y": round(y, 1),
                "speed": round(speed, 2),
                "moving": 1,
                "zone": zone_name
            }

            try:
                requests.post(URL, json=payload, timeout=1)
            except:
                pass

            time.sleep(0.04)  # smooth 25fps


if __name__ == "__main__":
    print("Starting Multi-Trolley Simulator...")

    while True:
        walk_path("Loading", "T01", speed=0.6)
        walk_path("QC", "T02", speed=0.8)
        walk_path("Dispatch", "T03", speed=1.0)