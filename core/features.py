import ast

def compute_features(seg):
    node = seg.node
    features = {
        "num_loops": 0,
        "num_arith": 0,
        "uses_io": 0,
        "uses_numpy": 0,
        "num_func_calls": 0,
        "uses_recursion": 0,
        "uses_list_comp": 0,
        "uses_dict": 0,
        "uses_classes": 0,
    }

    for n in ast.walk(node):
        if isinstance(n, (ast.For, ast.While)):
            features["num_loops"] += 1
        if isinstance(n, ast.BinOp):
            features["num_arith"] += 1
        if isinstance(n, ast.Call):
            features["num_func_calls"] += 1
            if isinstance(n.func, ast.Name) and n.func.id in ("print", "open", "input"):
                features["uses_io"] = 1
        if isinstance(n, ast.ListComp):
            features["uses_list_comp"] += 1
        if isinstance(n, ast.Dict):
            features["uses_dict"] += 1
        if isinstance(n, ast.ClassDef):
            features["uses_classes"] = 1

    seg.features = features
    return features
