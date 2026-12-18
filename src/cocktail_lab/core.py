"""ARA 1926 Cocktail Balance Lab — core model. Pure functions, stdlib only."""

DILUTION = {"shaken": 0.30, "stirred": 0.22, "built": 0.10}
DEMO = {
    "method": "shaken",
    "ingredients": [
        {"name": "blanco tequila", "ml": 50, "abv": 40, "sweet": 1, "sour": 0, "bitter": 1},
        {"name": "orange liqueur", "ml": 20, "abv": 30, "sweet": 8, "sour": 1, "bitter": 2},
        {"name": "lime juice", "ml": 25, "abv": 0, "sweet": 1, "sour": 9, "bitter": 0},
        {"name": "agave syrup", "ml": 5, "abv": 0, "sweet": 10, "sour": 0, "bitter": 0},
    ],
}


def _clamp10(v):
    try:
        return max(0.0, min(10.0, float(v)))
    except (TypeError, ValueError):
        return 0.0


def balance(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    method = str(data.get("method", "shaken")).lower()
    if method not in DILUTION:
        raise ValueError("method must be shaken, stirred or built")
    raw = data.get("ingredients")
    if not isinstance(raw, list) or not raw:
        raise ValueError("ingredients must be a non-empty array")
    ings = []
    for i, c in enumerate(raw):
        ml = float(c.get("ml", 0))
        if ml <= 0:
            raise ValueError("each ingredient needs ml > 0")
        ings.append({
            "name": str(c.get("name", "ingredient %d" % (i + 1))),
            "ml": ml,
            "abv": max(0.0, min(100.0, float(c.get("abv", 0)))),
            "sweet": _clamp10(c.get("sweet")), "sour": _clamp10(c.get("sour")),
            "bitter": _clamp10(c.get("bitter")),
        })
    volume = sum(i["ml"] for i in ings)
    water = volume * DILUTION[method]
    final_volume = volume + water
    alcohol_ml = sum(i["ml"] * i["abv"] / 100.0 for i in ings)
    final_abv = alcohol_ml / final_volume * 100.0
    idx = {k: sum(i["ml"] * i[k] for i in ings) / volume for k in ("sweet", "sour", "bitter")}
    ratio = idx["sweet"] / idx["sour"] if idx["sour"] > 0 else (9.9 if idx["sweet"] > 0 else 1.0)
    # Classic balanced zone: sweet:sour between 0.8 and 1.4.
    if 0.8 <= ratio <= 1.4:
        ratio_score = 100.0
    elif ratio < 0.8:
        ratio_score = max(0.0, 100.0 - (0.8 - ratio) * 120.0)
    else:
        ratio_score = max(0.0, 100.0 - (ratio - 1.4) * 55.0)
    abv_score = 100.0 if final_abv <= 22 else max(0.0, 100.0 - (final_abv - 22) * 6.0)
    score = round(0.75 * ratio_score + 0.25 * abv_score)
    if final_abv > 26:
        verdict = "strong"
        tip = "shake/stir longer or add ~%d ml water" % max(5, round(volume * 0.08))
    elif ratio > 1.4:
        verdict = "sweet"
        tip = "add ~%d ml citrus juice or cut syrup" % max(3, round(volume * 0.06))
    elif ratio < 0.8:
        verdict = "sour"
        tip = "add ~%d ml syrup (2:1) and re-taste" % max(3, round(volume * 0.05))
    else:
        verdict = "balanced"
        tip = "hold the recipe; adjust only by taste"
    return {
        "method": method, "verdict": verdict, "tip": tip, "score": score,
        "volumeMl": round(volume, 1), "dilutionWaterMl": round(water, 1),
        "finalVolumeMl": round(final_volume, 1), "finalAbv": round(final_abv, 1),
        "indices": {k: round(v, 2) for k, v in idx.items()},
        "sweetSourRatio": round(ratio, 2),
        "kpis": ["%d / 100" % score, "%.1f%%" % final_abv, "%d ml" % round(water)],
        "items": [{
            "label": i["name"], "value": "%d ml" % round(i["ml"]),
            "sub": "%g%% ABV · sweet %g · sour %g · bitter %g" % (i["abv"], i["sweet"], i["sour"], i["bitter"]),
            "level": round(i["ml"] / volume * 100),
        } for i in ings],
    }


def analyze(data):
    return balance(data)


def demo_result():
    return balance(DEMO)
