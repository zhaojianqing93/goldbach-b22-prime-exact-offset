import subprocess, base64, sys
sys.stdout.reconfigure(encoding="utf-8")

def fetch_file(path):
    out = subprocess.check_output(
        ["gh", "api", f"repos/CGandGameEngineLearner/goldbach-proofs/contents/{path}", "--jq", ".content"],
        text=True,
    )
    return base64.b64decode(out).decode("utf-8", errors="replace")

p10 = fetch_file("lean/Conjectures/Goldbach/B22PrimeDenseProductsExceptionalV3/Part10.lean")
idx = p10.find("/- Source unit IndependentFinish.lean -/")
print("=== IndependentFinish.lean ===")
print(p10[idx:])

p2 = fetch_file("lean/Conjectures/Goldbach/B22PrimeDenseProductsExceptionalV3/Part02.lean")
idx2 = p2.find("/- Source unit FrozenEmpty.lean -/")
end2 = p2.find("/- Source unit ", idx2 + 10)
print("\n=== FrozenEmpty.lean ===")
print(p2[idx2:end2])
