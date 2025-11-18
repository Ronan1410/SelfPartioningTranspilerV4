from .base import ensure_dir

def transpile(seg, outdir):
    ensure_dir(outdir)

    filename = f"seg_{seg.idx}.rs"
    path = f"{outdir}/{filename}"

    code = f"""
// AUTO Rust Segment {seg.idx}
/*
{seg.src}
*/
fn main() {{
    println!("Rust segment {seg.idx} placeholder");
}}
"""

    with open(path, "w") as f:
        f.write(code)

    run_cmd = f"rustc {filename} -o seg_{seg.idx} && ./seg_{seg.idx}"
    return code, filename, run_cmd
