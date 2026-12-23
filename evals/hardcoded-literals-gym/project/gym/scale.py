def read_scale(line):
    """One line from the scale in the hall."""
    parts = line.split(";")
    return {"weight": float(parts[2]), "fat": float(parts[5]), "water": float(parts[6])}
