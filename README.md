# SWYNEX Task 3 – Containerize Demo

## 1. Project Overview

This project demonstrates how to containerize a Python data validation application using Docker.

The application reads CSV input data, validates the records, and generates a validated output CSV file.

## 2. Technologies Used

- Python 3.12
- Docker
- Docker Desktop
- Visual Studio Code
- PowerShell

## 3. Project Structure

```text
SWYNEX-Task-3-Containerize-Demo/
│
├── input/
│   ├── practice-data.csv
│   ├── data-dictionary.csv
│   ├── validation-template.csv
│   ├── mock-input.json
│   ├── empty-data.csv
│   └── invalid-data.csv
│
├── output/
├── src/
│   └── validate_data.py
│
├── evidence/
├── Dockerfile
├── .dockerignore
└── README.md
```

## 4. Docker Implementation

The application is containerized using a Dockerfile.

Key configurations:

- Base image: `python:3.12-slim`
- Working directory: `/app`
- A non-root user named `appuser` is created.
- Application code and input data are copied into the image.
- Environment variables configure input and output file paths.
- The application runs as a non-root user.

## 5. Environment Configuration

The following environment variables are configured:

| Variable | Value |
|---|---|
| INPUT_FILE | `/app/input/practice-data.csv` |
| OUTPUT_FILE | `/app/output/validated-data.csv` |

## 6. Build and Run Instructions

### Build Docker Image

```bash
docker build -t swynex-task3 .
```

### Run Docker Container

```bash
docker run --rm swynex-task3
```

### Verify Non-Root User

```bash
docker run --rm swynex-task3 whoami
```

Expected output:

```text
appuser
```

### Verify Environment Variables

```bash
docker run --rm swynex-task3 printenv INPUT_FILE
docker run --rm swynex-task3 printenv OUTPUT_FILE
```

## 7. Data Validation

The application performs the following validations:

- Checks whether the input file exists.
- Checks whether the CSV file is empty.
- Checks required column names.
- Checks for empty run IDs.
- Checks for duplicate run IDs.
- Checks for negative or invalid duration values.

Valid records are written to the output CSV file.

## 8. Validation Test Cases

| Test Case | Expected Result | Observed Result |
|---|---|---|
| Normal Input | 24 valid records | 24 valid, 0 invalid |
| Empty Input | Empty file error | Input CSV is empty |
| Invalid Data | Negative duration rejected | 1 invalid record detected |

## 9. Evidence

Screenshots of the validation tests and Docker execution are maintained in the `evidence` folder.

- Test 1 – Normal Input
- Test 2 – Empty Input
- Test 3 – Invalid Data

## 10. Assumptions and Limitations

### Assumptions

- Input data is provided in CSV format.
- Required column names must match the expected schema.
- Duration values must be non-negative integers.
- Input data is synthetic practice data.

### Limitations

- This project is intended for local testing and demonstration.
- It does not use a cloud deployment platform.
- It does not include a database integration.
- Validation is limited to the implemented rules.

## 11. Conclusion

This project demonstrates Python application containerization using Docker, environment-based configuration, non-root container execution, and data validation through multiple test cases.