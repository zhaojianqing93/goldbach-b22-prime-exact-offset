import subprocess, base64, sys
sys.stdout.reconfigure(encoding="utf-8")

def fetch_file(path):
    out = subprocess.check_output(
        ["gh", "api", f"repos/CGandGameEngineLearner/goldbach-proofs/contents/{path}", "--jq", ".content"],
        text=True,
    )
    return base64.b64decode(out).decode("utf-8", errors="replace")

def dump_unit(txt, unit_name, max_chars=2600):
    tag = f"/- Source unit {unit_name} -/"
    idx = txt.find(tag)
    if idx == -1:
        print(f"[NOT FOUND] {unit_name}")
        return
    end = txt.find("/- Source unit ", idx + len(tag))
    if end == -1:
        end = len(txt)
    chunk = txt[idx:end]
    print(f"=== {unit_name} (len={len(chunk)}) ===")
    print(chunk[:max_chars])

p5 = fetch_file("lean/Conjectures/Goldbach/B22PrimeDenseProductsExceptionalV3/Part05.lean")
dump_unit(p5, "ArcTarget.lean", 2200)
dump_unit(p5, "SmallPrincipal.lean", 2200)

p7 = fetch_file("lean/Conjectures/Goldbach/B22PrimeDenseProductsExceptionalV3/Part07.lean")
dump_unit(p7, "EveryBand.lean", 2500)
