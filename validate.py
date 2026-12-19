"""Task 01 - Specify logic. Synthetic practice data only. Run: python3 validate.py"""
import csv

def logic(reset, enable, a, b):
    """expected_output = (NOT reset) AND enable AND input_a AND input_b"""
    for name, v in (("reset", reset), ("enable", enable), ("input_a", a), ("input_b", b)):
        if v is None or str(v).strip() == "":
            raise ValueError(f"missing value for {name}")
        if str(v).strip() not in ("0", "1"):
            raise ValueError(f"{name}={v!r} is not 0 or 1")
    r, e, x, y = (int(str(v).strip()) for v in (reset, enable, a, b))
    return 0 if r == 1 else (e & x & y)

rows = list(csv.DictReader(open("practice-data.csv", newline="")))
out, mism = [], 0
for row in rows:
    got = logic(row["reset"], row["enable"], row["input_a"], row["input_b"])
    ok = got == int(row["expected_output"])
    mism += (not ok)
    out.append({**row, "computed_output": got, "match": "PASS" if ok else "FAIL"})

with open("truth-table.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys()))
    w.writeheader(); w.writerows(out)

log = [f"Full truth table: {len(rows)} rows checked, {mism} mismatches"]

# Test 1: normal case (T08: all enabled, no reset)
log.append(f"V01 normal T08 (0,1,1,1) -> observed {logic(0,1,1,1)}")
# Test 2: missing input
try:
    logic(0, 1, "", 1); log.append("V02 missing input_a -> observed NO ERROR")
except ValueError as e:
    log.append(f"V02 missing input_a -> observed ValueError: {e}")
# Test 3: constraint violation (non-binary)
try:
    logic(0, 1, 2, 1); log.append("V03 input_a=2 -> observed NO ERROR")
except ValueError as e:
    log.append(f"V03 input_a=2 -> observed ValueError: {e}")
# Test 4: reset priority
log.append(f"V04 reset priority T16 (1,1,1,1) -> observed {logic(1,1,1,1)}")

open("validation-log.txt", "w").write("\n".join(log) + "\n")
print("\n".join(log))
