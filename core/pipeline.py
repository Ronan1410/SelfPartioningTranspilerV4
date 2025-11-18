from .segmenter import split_into_segments
from .features import compute_features
from .comfort import comfort_score
from .orchestrator import run_segments

def pipeline_process(source: str, fine_split=False):
    segments = split_into_segments(source, fine_split=fine_split)

    for seg in segments:
        compute_features(seg)
        comfort_score(seg)

    results = run_segments(segments)
    return segments, results
