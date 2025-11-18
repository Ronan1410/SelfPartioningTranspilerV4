LANGS = ["rust", "cpp", "go", "java", "python"]

WEIGHTS = {
    "rust":  {"num_arith": 2, "num_loops": 1},
    "cpp":   {"num_arith": 1.5, "num_loops": 1},
    "go":    {"uses_io": 2, "uses_dict": 1},
    "java":  {"uses_classes": 3, "uses_dict": 1},
}

def comfort_score(seg):
    scores = {}

    for lang in LANGS:
        if lang == "python":
            scores[lang] = 0
            continue

        total = 0
        for feat, val in seg.features.items():
            total += val * WEIGHTS.get(lang, {}).get(feat, 0)
        scores[lang] = total

    best = max(scores.items(), key=lambda x: x[1])[0]

    # fallback
    if scores[best] < 0.1:
        best = "python"

    seg.assigned_lang = best
    return scores
