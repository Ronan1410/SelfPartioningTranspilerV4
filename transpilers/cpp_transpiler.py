from .base import ensure_dir

def transpile(seg, outdir):
    ensure_dir(outdir)

    filename = f"seg_{seg.idx}.cpp"

    code = f"""
// AUTO C++ Segment {seg.idx}
/*
{seg.src}
*/
#include <iostream>
int main(){{
    std::cout << "C++ segment {seg.idx} placeholder\\n";
    return 0;
}}
"""

    with open(f"{outdir}/{filename}", "w") as f:
        f.write(code)

    cmd = f"g++ {filename} -o seg_{seg.idx} && ./seg_{seg.idx}"
    return code, filename, cmd
