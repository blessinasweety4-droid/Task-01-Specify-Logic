# Task 01 - Specify Logic (VLSI Design Internship)

All data here is **synthetic practice data**. No personal information, credentials or real records are included.

## Files
| File | Purpose |
|---|---|
| `practice-data.csv` | Original input (unchanged), 16 records, 6 fields |
| `data-dictionary.csv` | Original field descriptions (unchanged) |
| `truth-table.csv` | **Main deliverable**: truth table, with `computed_output` and `match` columns added |
| `validation-template.csv` | Validation cases with expected result, observed result and evidence |
| `validation-log.txt` | Raw output of `validate.py` (evidence) |
| `validate.py` | Script that builds the truth table and runs the validation cases |

## Logic specification
Inputs: `reset`, `enable`, `input_a`, `input_b` (each 0 or 1). Output: `expected_output`.

    output = (NOT reset) AND enable AND input_a AND input_b

The output is 1 only for case T08 (reset=0, enable=1, input_a=1, input_b=1). Reset forces the output to 0 in every case (T09-T16).

## Clock and reset assumptions
These are my assumptions, because the supplied data has no clock column:
1. The truth table describes the combinational function. Each row is the steady-state result after the inputs settle.
2. If the output is registered, it is sampled on the **rising edge** of a single clock. Inputs are stable before the edge (setup/hold met).
3. `reset` is **active-high** and has **priority** over `enable` and the data inputs.
4. For the table, reset is treated as synchronous. Reset has no clock in the data, so timing differences between sync and async reset are not modelled.
5. All signals are single-bit and only take the values 0 or 1.

## Workflow (original to output)
1. Keep the original `practice-data.csv` unchanged.
2. Run `python3 validate.py` (Python 3, standard library only).
3. The script reads the original, computes the output from the rule above, compares it to `expected_output`, and writes `truth-table.csv`.
4. It then runs the validation cases and writes `validation-log.txt`.

## Changes made to the original data
- `practice-data.csv` and `data-dictionary.csv` were **not modified**.
- `truth-table.csv` is a working output: same 16 rows and 6 original fields, plus two added columns, `computed_output` (calculated by `validate.py`) and `match` (PASS/FAIL against `expected_output`).
- No missing values were replaced or filled in.

## Validation summary
| ID | Case | Result |
|---|---|---|
| T01 | Normal input (T08) | PASS |
| T02 | Missing input (empty `input_a`) | PASS: rejected, not silently replaced |
| T03 | Constraint violation (`input_a=2`) | PASS: rejected |
| T04 | Reset priority (T16) | PASS |
| T05 | Full 16-row comparison | PASS, 0 mismatches |

Details are in `validation-template.csv`.

## Limitations
- No clock waveform or timing simulation; only the logic function is specified.
- The 16 rows cover every combination of 4 binary inputs, but not invalid or unknown (X/Z) states beyond the two rejection tests.
- Sync vs async reset behaviour is assumed, not derived from the data.
- A second upload, `practice-data_1.csv`, was byte-identical to `practice-data.csv`, so only one copy is included.
