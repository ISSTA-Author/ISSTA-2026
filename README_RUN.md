# Running the Merger

All commands below are intended to be run from the `uploads/` folder.

## 1) Run on the solutions.json in this uploads folder

This uses the generic runner and writes outputs next to the input file.

```bash
python3 software_code/run_merge.py \
  --input software_code/solutions.json \
  --out software_code/merged.c \
  --merge-report software_code/merge_report.json \
  --confidence-report software_code/confidence_report.json
```

## 2) Run for any problem in the Atcoder-350 folder

This uses the dataset-local runner (and its local tools copy).

```bash
cd Atcoder-350
python3 run_merge_problem.py 350A
```

Outputs will be written to `uploads/Atcoder-350/350A/`.

## 3) Run for any problem in the HumanEval-C folder (one model)

Example for GPT; the same command structure applies to `meta_llama_codes`.

```bash
cd HumanEval-C/gpt_codes
python3 run_merge_problem.py 000_has_close_elements
```

Outputs will be written to `uploads/HumanEval-C/gpt_codes/000_has_close_elements/`.

## Verify outputs

```bash
ls software_code/merged.c software_code/confidence_report.json
ls Atcoder-350/350A/merged.c Atcoder-350/350A/confidence_report.json
ls HumanEval-C/gpt_codes/000_has_close_elements/merged.c \
   HumanEval-C/gpt_codes/000_has_close_elements/confidence_report.json
```
