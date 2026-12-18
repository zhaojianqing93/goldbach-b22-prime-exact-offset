import subprocess, json, base64, re, sys
sys.stdout.reconfigure(encoding="utf-8")

for i in range(1, 11):
    name = f"Part{i:02d}.lean"
    out = subprocess.check_output(
        ["gh", "api", f"repos/CGandGameEngineLearner/goldbach-proofs/contents/lean/Conjectures/Goldbach/B22PrimeDenseProductsExceptionalV3/{name}", "--jq", ".content"],
        text=True,
    )
    txt = base64.b64decode(out).decode("utf-8", errors="replace")
    units = re.findall(r"/- Source unit ([^\n]+) -/", txt)
    imports = re.findall(r"^import\s+([^\n]+)", txt, flags=re.M)
    print(f"=== {name} (len={len(txt)}) imports={imports} ===")
    for u in units:
        print(f"  unit: {u}")
    # Also print the last 2 theorem names
    thms = re.findall(r"^theorem\s+([A-Za-z0-9_.']+)", txt, flags=re.M)
    if thms:
        print(f"  last theorems: {thms[-4:]}")
