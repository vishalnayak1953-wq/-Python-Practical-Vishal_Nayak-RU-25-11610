# Python Practical Assignment - Vishal Nayak

**Name:** Vishal Nayak  
**ERP ID (used as the repository identifier):** RU-25-11610  
**Course:** B.Tech CSE (AI & ML), Semester 3

## Questions attempted

| Unit | Question numbers | Practical titles |
|---|---|---|
| Unit 1 | 1.2, 1.3 | Text Forensics & Password Policy Auditor; Immutable Student Gradebook Analytics |
| Unit 2 | 2.1, 2.3 | Modular Retail Inventory & Billing System; Fault-Tolerant Scientific Calculator & Logger |
| Unit 3 | 3.1, 3.2 | Multi-Account Banking Application; University Employee & Payroll System |
| Unit 4 | 4.1, 4.3 | Multi-File Log Analyzer; NumPy Numerical Weather/Sales Matrix Analyzer |
| Unit 5 | 5.1, 5.2 | Sales Data Cleaning & Aggregation; Student Performance Charts |

## Repository structure

```text
Python-Practical-VishalNayak-RU-25-11610/
├── README.md
├── requirements.txt
├── Unit_1/
│   ├── Q1_2.py
│   └── Q1_3.py
├── Unit_2/
│   ├── billing_utils.py
│   ├── Q2_1.py
│   └── Q2_3.py
├── Unit_3/
│   ├── Q3_1.py
│   └── Q3_2.py
├── Unit_4/
│   ├── Q4_1.py
│   ├── Q4_3.py
│   └── generated text reports and server log
└── Unit_5/
    ├── Q5_1.py
    ├── Q5_2.py
    ├── CSV datasets and summaries
    └── PNG charts
```

## Requirements

Python 3.10 or newer is recommended. Install the libraries with:

```bash
pip install -r requirements.txt
```

## How to run

Open a terminal in the repository folder and run one program at a time:

```bash
python Unit_1/Q1_2.py
python Unit_1/Q1_3.py
python Unit_2/Q2_1.py
python Unit_2/Q2_3.py
python Unit_3/Q3_1.py
python Unit_3/Q3_2.py
python Unit_4/Q4_1.py
python Unit_4/Q4_3.py
python Unit_5/Q5_1.py
python Unit_5/Q5_2.py
```

`Q2_1.py` imports `billing_utils.py`, so keep both files in the same `Unit_2` folder. The Unit 4 and Unit 5 programs generate or refresh their output files when run.

## Notes

- Each practical source file starts with the student's name, identifier, unit, and question number.
- Unit 2 Question 2.1 uses a separate custom helper module as required.
- Unit 4 Question 4.1 creates a sample `server.log` with 24 entries, then writes `report.txt` and appends to `audit.txt`.
- Unit 5 Question 5.2 creates three high-resolution PNG charts.
- The assignment asks for a roll number. This package uses the ERP ID you provided; replace it in the repository name, README, and source-file headers if your official roll number is different.
