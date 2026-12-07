import math


def stopping_sight_distance(speed_kmh, grade_percent=0.0,
                            friction=0.35, reaction_time=2.5):
    """Stopping sight distance in meters (AASHTO formula)."""
    reaction = 0.278 * speed_kmh * reaction_time
    braking = speed_kmh ** 2 / (254 * (friction + grade_percent / 100))
    return reaction + braking


def horizontal_curve(radius, delta_deg):
    """Simple circular curve elements (meters)."""
    half = math.radians(delta_deg) / 2
    return {
        "T (tangent)": radius * math.tan(half),
        "L (curve length)": math.pi * radius * delta_deg / 180,
        "LC (long chord)": 2 * radius * math.sin(half),
        "E (external)": radius * (1 / math.cos(half) - 1),
        "M (middle ordinate)": radius * (1 - math.cos(half)),
    }


if __name__ == "__main__":
    v = float(input("Design speed (km/h): "))
    print(f"SSD = {stopping_sight_distance(v):.1f} m")

    r = float(input("Curve radius (m): "))
    d = float(input("Deflection angle (degrees): "))
    for name, value in horizontal_curve(r, d).items():
        print(f"{name} = {value:.2f} m")
