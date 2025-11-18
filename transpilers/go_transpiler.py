from .base import ensure_dir

def transpile(seg, outdir):
    ensure_dir(outdir)

    filename = f"seg_{seg.idx}.go"

    code = f"""
// AUTO Go Segment {seg.idx}
/*
{seg.src}
*/
package main
import "fmt"
func main() {{
    fmt.Println("Go segment {seg.idx} placeholder")
}}
"""

    with open(f"{outdir}/{filename}", "w") as f:
        f.write(code)

    return code, filename, f"go run {filename}"
