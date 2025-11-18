from .base import ensure_dir
import textwrap

def transpile(seg, outdir):
    ensure_dir(outdir)

    filename = f"seg_{seg.idx}.py"

    code = textwrap.dedent(f"""
    # AUTO Python Wrapper Segment {seg.idx}
    import json

    with open("state.json","r") as f:
        state = json.load(f)

    # Original code:
    {seg.src}

    with open("state.json","w") as f:
        json.dump(state, f)
    """)

    with open(f"{outdir}/{filename}", "w") as f:
        f.write(code)

    return code, filename, f"python3 {filename}"
