# HumanEval-C (Meta Llama) - Merge Regeneration Guide

This folder contains HumanEval-C problems generated with Meta Llama. Each problem lives in
its own subfolder (for example `000_has_close_elements`) and includes a `solutions.json` file.

## Requirements
- Python 3.x
- A working C parser backend (libclang recommended; tree-sitter fallback)

## Run the merger for one problem
From this folder:

```bash
python3 run_merge_problem.py 000_has_close_elements
```

This will (re)generate the following files inside the problem folder:
- `merged.c`
- `merge_report.json`
- `confidence_report.json`

## Verify outputs
Example verification commands:

```bash
ls 000_has_close_elements/merged.c 000_has_close_elements/confidence_report.json
python3 -c "import json; print(json.load(open('000_has_close_elements/confidence_report.json'))['overall_metrics'])"
```

## Notes
- Use a relative problem name (subfolder) or an absolute path.
- Optional flags are available: `--threshold`, `--max-rounds`, `--verbose`.
