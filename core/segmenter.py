import ast
from typing import List

class Segment:
    def __init__(self, node, idx, source):
        self.node = node
        self.idx = idx
        self.source = source
        self.src = ast.get_source_segment(source, node)
        self.features = {}
        self.assigned_lang = None
        self.transpiled_code = None


def split_into_segments(source: str, fine_split=False) -> List[Segment]:
    tree = ast.parse(source)
    segments = []
    idx = 0

    for node in tree.body:
        seg = Segment(node, idx, source)
        segments.append(seg)
        idx += 1

        if fine_split and isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for inner in node.body:
                seg = Segment(inner, idx, source)
                segments.append(seg)
                idx += 1

    return segments
