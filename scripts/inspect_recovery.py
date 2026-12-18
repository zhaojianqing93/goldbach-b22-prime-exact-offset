import subprocess, base64, sys
sys.stdout.reconfigure(encoding="utf-8")

def fetch_file(path):
    out = subprocess.check_output(
        ["gh", "api", f"repos/CGandGameEngineLearner/goldbach-proofs/contents/{path}", "--jq", ".content"],
        text=True,
    )
    return base64.b64decode(out).decode("utf-8", errors="replace")

# Check B22PrimeNonzeroInteriorRecovery.lean or its Finish.lean to see exact wiring
p_rec = fetch_file("lean/Conjectures/Goldbach/B22PrimeNonzeroInteriorRecovery/Finish.lean")
print("=== B22PrimeNonzeroInteriorRecovery/Finish.lean (tail 2500) ===")
print(p_rec[-2500:])
