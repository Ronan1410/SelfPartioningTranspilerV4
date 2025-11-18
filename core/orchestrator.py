import os, json, subprocess
from transpilers import (
    rust_transpiler,
    cpp_transpiler,
    go_transpiler,
    java_transpiler,
    python_wrapper
)


MAP = {
    "rust":  rust_transpiler.transpile,
    "cpp":   cpp_transpiler.transpile,
    "go":    go_transpiler.transpile,
    "java":  java_transpiler.transpile,
    "python": python_wrapper.transpile,
}


def write_and_build(seg, outdir):
    lang = seg.assigned_lang
    generator = MAP[lang]

    code, filename, run_cmd = generator(seg, outdir)

    seg.transpiled_code = code
    return filename, run_cmd


def run_segments(segments, outdir="build/segments"):
    os.makedirs(outdir, exist_ok=True)

    # initialize state.json
    state_path = os.path.join(outdir, "state.json")
    with open(state_path, "w") as f:
        json.dump({}, f)

    results = []

    for seg in segments:
        filename, cmd = write_and_build(seg, outdir)

        print(f"\n[RUN] Segment {seg.idx} ({seg.assigned_lang})")
        proc = subprocess.run(
            cmd,
            shell=True,
            cwd=outdir,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True
        )

        stdout, stderr = proc.stdout, proc.stderr

        results.append({
            "seg": seg.idx,
            "lang": seg.assigned_lang,
            "stdout": stdout,
            "stderr": stderr
        })

    return results
