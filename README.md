# Generative Prompt Age Estimation

## Project Overview
This project documents the CAP6415 Generative Prompt Age Estimation Kaggle Competition at Florida Atlantic University.

## Repository Files
- reproduce_submission.py: Recreates the submission from saved predictions.
- requirements.txt: Required Python dependencies.
- README.md: Project documentation.

## Installation

```bash
python3 -m pip install -r requirements.txt
```

## Data Preparation
Create a folder named data.
Download the original submitted CSV from Kaggle and save it as:

data/original_submission.csv

## Execution

```bash
python3 reproduce_submission.py
```

## Kaggle Results
- Public score: 17.63
- Total predictions: 96
- Output file: submission.csv
- Submission selected for final scoring.
- Recreated CSV verified against the original submission.

## Limitations
The script reproduces previously saved predictions.
It does not train an age estimation model or generate new predictions from images.
The original submission CSV is required.

## Course
CAP6415 - Florida Atlantic University
