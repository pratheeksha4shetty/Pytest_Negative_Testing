# Pytest Negative Testing

## About This Project

This project demonstrates the practical implementation of Negative Testing using Python and Pytest. It focuses on validating application behaviour when invalid, incorrect, or missing input data is provided.

## Topics Covered

- Introduction to Negative Testing
- Login Validation
- Empty Username Validation
- Empty Password Validation
- Invalid Username Testing
- Incorrect Password Testing
- Both Fields Empty Validation
- Parametrized Negative Testing
- Assertions in Pytest

## Technologies Used

- Python
- Pytest
- Visual Studio Code
- Git and GitHub

## Installation

Install Pytest:

```bash
pip install pytest
```

## Project Structure

```text
Pytest_Negative_Testing/
│
├── test_negative_cases.py
├── .gitignore
└── README.md
```

## How to Run the Tests

Run all test cases:

```bash
pytest -v -s
```

Run a specific test file:

```bash
pytest -v -s test_negative_cases.py
```

## Test Scenarios

### 1. Empty Username
Validates the application response when the username is empty.

### 2. Empty Password
Checks whether the application displays the appropriate validation message when the password is missing.

### 3. Invalid Username
Verifies the application's response to an incorrect username.

### 4. Incorrect Password
Checks how the application handles an incorrect password.

### 5. Both Fields Empty
Validates the response when both username and password are empty.

### 6. Parametrized Negative Testing
Uses `@pytest.mark.parametrize` to execute multiple negative login scenarios with different input combinations.

## Test Execution Result

- Individual Negative Test Cases – 5
- Parametrized Negative Test Cases – 5
- Total Test Executions – 10
- Expected Result – 10 Passed

## Purpose

The main objective of this project is to understand negative testing techniques, validate invalid input scenarios, and practise writing reusable test cases using Pytest for Python automation testing.
