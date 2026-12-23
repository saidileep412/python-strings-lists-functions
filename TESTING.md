# Employee Management System - Testing

The following test cases were performed to check the application.

## Basic Application Testing

| Test No. | Test Scenario | Expected Result | Actual Result |
|---|---|---|---|
|---|---|---|---|
| 1 | Add multiple employees | Employees should be added successfully. | Passed |
| 2 | Add duplicate employee | Display a duplicate employee error message. | Passed |
| 3 | Add empty employee name | Display a required-field validation message. | Passed |
| 4 | Search existing employee | Display employee details. | Passed |
| 5 | Search nonexistent employee | Display "Employee not found." | Passed |
| 6 | Remove employee | Employee should be removed successfully. | Passed |
| 7 | Display employee count | Display the correct employee count. | Passed |
| 8 | Enter invalid menu option | Display an invalid choice message. | Passed |
| 9 | Exit application | Program should stop running. | Passed |

**Result:** All 9 basic application tests passed successfully.

## JSON Data Persistence Testing

| Test | Expected Result | Actual Result |
|---|---|---|
| Add three employees | All three employees are saved. | Passed |
| Close and restart application | All three records are loaded. | Passed |
| Remove employee ID 102 | Kiran is removed and changes are saved. | Passed |
| Restart application again | Only Ravi and Suresh are displayed. | Passed |

**Result:** All JSON data persistence tests passed successfully.

## Unit Tests

Command executed:

`python -m unittest -v`

Actual output:

```text
test_id_exists_false (test_employee_manager.TestEmployeeValidation) ... ok
test_id_exists_true (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_required_empty (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_required_valid (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_invalid (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_negative (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_valid (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_zero (test_employee_manager.TestEmployeeValidation) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.001s
OK
```

**Result:** All 8 automated unit tests passed successfully.

## General Application Retesting

| Test No. | Test Scenario | Expected Result | Actual Result |
|---|---|---|---|
| 1 | Add employee | Employee should be added successfully. | Passed |
| 2 | View all employees | All employee records should be displayed. | Passed - 3 employees displayed |
| 3 | Search existing employee | Employee should be found. | Passed |
| 4 | Search nonexistent employee | Display "Employee not found." | Passed |
| 5 | Remove employee | Employee should be removed successfully. | Passed |
| 6 | Display employee count | Display the correct employee count. | Passed - 2 employees |
| 7 | Enter invalid menu option | Display an invalid option message. | Passed |
| 8 | Exit application | Display goodbye message and exit. | Passed |

**Result:** All 8 general application retests passed successfully.

## Day 5 Manual Tests

**Date:** 22 December 2026

| Test No. | Test Scenario | Expected Result | Actual Result |
|---|---|---|---|
| 1 | Enter salary abc | Reject invalid salary input. | Passed - Salary must be a number |
| 2 | Enter salary -5000 | Reject negative salary. | Passed - Salary cannot be negative |
| 3 | Enter salary 25000 | Accept valid salary. | Passed - Employee record saved successfully |
| 4 | Enter empty employee ID | Display a required-field validation message. | Passed - The field cannot be empty |
| 5 | Enter duplicate employee ID | Reject duplicate employee ID. | Passed - Employee ID already exists |
| 6 | Start application with missing JSON file | Handle missing file without crashing. | Passed - Started with an empty list |
| 7 | Start application with invalid JSON file | Handle invalid JSON without crashing. | Passed - Error message displayed and application continued |
| 8 | Restart application after saving employee records | Previously saved employee records should load successfully. | Passed - All three saved employee records loaded successfully |

## Final Result

- Basic application testing: 9/9 passed.
- JSON data persistence testing: 4/4 passed.
- Automated unit testing: 8/8 passed.
- General application retesting: 8/8 passed.
- Day 5 manual testing: 8/8 passed.

The Employee Management System successfully handles input validation,
duplicate employee IDs, invalid salaries, missing JSON files and
invalid JSON data.

All Day 5 manual tests were completed successfully.
The Employee Management System works as expected.


## SQLite Practice

The SQLite practice program was tested successfully.

### Terminal Output
```text
 employee record inserted successfully!

Employee Records:
('101', 'nani', 'it', 20000.0)
('102', 'ravi', 'hr', 30000.0)
('103', 'mani', 'cam', 40000.0)

Error: Employee ID already exists.
```

### Test Results

| Test Scenario | Result |
|---|---|
| Database connection | Passed |
| Employee table creation | Passed |
| Insert three employees using placeholders | Passed |
| Display all employee records | Passed |
| Duplicate ID exception handling | Passed |

### Conclusion

All SQLite practice test cases passed successfully.

## SQLite Employee Manager

### Unit Testing

Command: `python -m unittest -v`

Actual output:

```text
Ran 8 tests in 0.003s

OK
```

All 8 existing unit tests passed successfully.

### Manual Testing

| Test | Expected Result | Actual Result |
|---|---|---|
| Add two employees | Both saved | Passed |
| Add duplicate ID | Employee ID already exists! | Passed |
| Salary abc | Error and ask again | Passed |
| View all employees | Both employees displayed | Passed |
| Search existing and missing ID | Found / Employee not found. | Passed |
| Remove one employee and check count | Count is 1 | Passed |
| Exit, restart and view | Remaining employee displayed | Passed |

### Conclusion

All seven manual tests and eight unit tests passed successfully.
Employee records are stored and retained using SQLite.