# Drug Interaction Checker

A Python tool to identify dangerous drug combinations in patient medication lists.

## What it does

- Reads patient medication lists from a text file
- Cross-references against known dangerous drug interactions
- Reports all patients with potential drug-drug interactions
- Counts total interactions and affected patients

## How to use

1. Prepare two data files:
   - `interactions.txt` - Known dangerous drug pairs (format: `Drug1,Drug2`)
   - `patients.txt` - Patient medications (format: `PatientID|Med1,Med2,Med3`)

2. Run the script:
```bash
   python interaction_checker.py
```

3. Review the output report showing all detected interactions

## Example output
```
DRUG INTERACTION REPORT
=======================

Patient p001: warfarin + aspirin
Patient p003: warfarin + nsaids
Patient p004: metformin + alcohol
...

Total interactions found: 11
Total patients with interactions: 11
```

## Technical details

- Uses Python sets for O(1) lookup performance
- Handles bidirectional matching (Drug A + Drug B = Drug B + Drug A)
- Nested loops generate all medication pairs per patient
- Case-insensitive matching

## Pharmacy relevance

This tool demonstrates automated clinical decision support for:
- Medication therapy management (MTM)
- Prior authorization screening
- Clinical pharmacist workflow optimization
- Patient safety monitoring

## Built with

- Python 3.x
- Standard library only (no external dependencies)

## Learning context

Built as part of self-directed Python learning to bridge clinical pharmacy knowledge with programming skills. This project demonstrates:
- File I/O operations
- Data structure optimization (sets vs lists)
- Algorithm design (pair generation)
- Real-world healthcare application

---

**Transparency note:** Developed with AI assistance (Claude) for learning purposes. Core logic and implementation decisions made independently with guidance on advanced patterns (set operations, nested loops). 