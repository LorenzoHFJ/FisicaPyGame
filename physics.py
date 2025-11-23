gravity = -0.1

def gravity_pull(obj):
    p = obj["p"]

    if p["ay"] != gravity:
        p["ay"] = gravity

def update_obj(obj):
    p = obj["p"]

    aa = p["aa"]
    ax = p["ax"]
    ay = p["ay"]

    p["va"] += aa
    p["vx"] += ax
    p["vy"] += ay

    p["a"] += p["va"]
    p["x"] += p["vx"]
    p["y"] += p["vy"]

def collision(l1, l2):