from .base import ensure_dir

def transpile(seg, outdir):
    ensure_dir(outdir)

    classname = f"Seg{seg.idx}"
    filename = f"{classname}.java"

    code = f"""
// AUTO Java Segment {seg.idx}
/*
{seg.src}
*/
public class {classname} {{
    public static void main(String[] args) {{
        System.out.println("Java segment {seg.idx} placeholder");
    }}
}}
"""

    with open(f"{outdir}/{filename}", "w") as f:
        f.write(code)

    cmd = f"javac {filename} && java {classname}"
    return code, filename, cmd
