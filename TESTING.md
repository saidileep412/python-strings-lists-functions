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

## Day 7 Corrections - Unit Test Results

Command: `python -m unittest -v`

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
Ran 8 tests in 0.002s

OK
```

Result: All 8 unit tests passed successfully.

## Update Employee

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Update existing employee ID 999 | New department and salary shown in View all | Department changed to HR and salary to 50000.0 | Passed |
| Update missing ID 888 | Employee not found. | Employee not found. | Passed |
| Enter invalid salary abc | Error and ask again | Salary must be a number | Passed |
| Enter negative salary -2500 | Error and ask again | Salary cannot be negative | Passed |
| Enter empty department | Error and ask again | This field cannot be empty | Passed |
| Restart after update | Updated values still shown | Department: finance, Salary: 60000.0 | Passed |

### Conclusion

All Update Employee test scenarios were completed successfully.
Invalid inputs were rejected, and updated employee details
were retained after restarting the application.

## Day 9 - Employee Class Testing

**Date:** 28 December 2026

### Unit Testing

Command: `python -m unittest -v`

Actual output:

```text
test_attributes (test_employee.TestEmployee) ... ok
test_independent_objects (test_employee.TestEmployee) ... ok
test_to_tuple (test_employee.TestEmployee) ... ok
test_id_exists_false (test_employee_manager.TestEmployeeValidation) ... ok
test_id_exists_true (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_required_empty (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_required_valid (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_invalid (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_negative (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_valid (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_zero (test_employee_manager.TestEmployeeValidation) ... ok

----------------------------------------------------------------------
Ran 11 tests in 0.001s

OK
```

### Result

All 11 unit tests passed successfully, including the three new Employee class tests.

### Day 9 - Manual Testing

| Test | Expected Result | Actual Result |
|---|---|---|
| Add employee | Employee saved using to_tuple() | Passed |
| View employees | Employee details displayed using display() | Passed |
| Search employee | Correct employee details displayed | Passed |
| Update employee | Department and salary updated successfully | Passed |

### Conclusion

All 11 unit tests and 4 manual tests passed successfully.
The Employee class was integrated into the SQLite application
without changing the existing functionality.

## Day 10 - Employee Repository Testing

Date: 29 December 2026

### Unit Testing

Command executed:

```bash
python -m unittest -v
```

Actual terminal output:

```text
test_attributes (test_employee.TestEmployee) ... ok
test_independent_objects (test_employee.TestEmployee) ... ok
test_to_tuple (test_employee.TestEmployee) ... ok
test_id_exists_false (test_employee_manager.TestEmployeeValidation) ... ok
test_id_exists_true (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_required_empty (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_required_valid (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_invalid (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_negative (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_valid (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_zero (test_employee_manager.TestEmployeeValidation) ... ok
test_add_and_find (test_employee_repository.TestEmployeeRepository) ... ok
test_duplicate_id (test_employee_repository.TestEmployeeRepository) ... ok
test_get_all (test_employee_repository.TestEmployeeRepository) ... ok
test_remove_and_count (test_employee_repository.TestEmployeeRepository) ... ok
test_remove_nonexistent (test_employee_repository.TestEmployeeRepository) ... ok
test_update_employee (test_employee_repository.TestEmployeeRepository) ... ok

----------------------------------------------------------------------
Ran 17 tests in 0.017s

OK
```

### Manual Testing

| Test | Expected Result | Actual Result | Status |
|---|---|---|---|
| Add employee | Employee added successfully | Employee 501 added with salary 25000 | Passed |
| View all employees | Display all employees | Four employees displayed | Passed |
| Search employee | Display matching employee | Employee 501 found | Passed |
| Update employee | Update department and salary | Department updated to HR and salary to 50000 | Passed |
| Remove employee | Remove selected employee | Employee 501 removed successfully | Passed |
| Employee count | Display correct count | Total employees: 3 | Passed |
| Data persistence | Retain records after restart | Three remaining employees displayed after restarting | Passed |

### Conclusion

All 17 unit tests and 7 manual tests passed successfully.

The EmployeeRepository class separates database operations from the application menu.

An in-memory SQLite database is used for unit testing to avoid modifying the actual employee database.

## Employee API Testing

The FastAPI application was tested successfully using a web browser.

| URL | Expected Result | Actual Result |
|---|---|---|
| http://127.0.0.1:8000/hello | Returns the message "Employee API is running". | Passed |
| http://127.0.0.1:8000/employees | Returns all employee records in JSON format. | Passed |
| http://127.0.0.1:8000/docs | Displays FastAPI interactive documentation with both GET endpoints. | Passed |

### Conclusion

Both GET endpoints are working successfully. Employee records are retrieved from the existing SQLite database using EmployeeRepository.

FastAPI documentation was also verified successfully.

## Day 12 API Testing

Date: 30 December 2026

Testing tool: FastAPI Swagger UI (/docs)
| Test | Expected Status | Actual Status | Response | Result |
|---|---|---|---|---|
| POST new employee 207 | 201 | 201 | Employee added successfully | Pass |
| POST duplicate ID 207 | 409 | 409 | Employee ID already exists | Pass |
| POST negative salary -100 | 400 | 400 | Salary cannot be negative | Pass |
| POST empty name | 400 | 400 | This field cannot be empty | Pass |
| POST salary abc | 422 | 422 | Input should be a valid number | Pass |
| GET employee 207 | 200 | 200 | Correct employee details | Pass |
| GET nonexistent ID 888 | 404 | 404 | Employee not found | Pass |
| PUT employee 207 | 200 | 200 | Employee updated successfully | Pass |
| GET updated employee 208 (retest) | 200 | 200 | Department was IT and salary was 45000 | Pass |
| DELETE employee 207 | 200 | 200 | Successful deletion confirmed in terminal | Pass |
| GET deleted employee 207 | 404 | 404 | Employee not found | Pass |
| DELETE nonexistent ID 888 | 404 | 404 | Employee not found | Pass |

Note: ID 888 was used instead of 999 because employee 999 already exists in my database.
### Day 12 Unit Testing

Command: `python -m unittest -v`

Actual output:

```text
test_attributes (test_employee.TestEmployee) ... ok
test_independent_objects (test_employee.TestEmployee) ... ok
test_to_tuple (test_employee.TestEmployee) ... ok
test_id_exists_false (test_employee_manager.TestEmployeeValidation) ... ok
test_id_exists_true (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_required_empty (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_required_valid (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_invalid (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_negative (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_valid (test_employee_manager.TestEmployeeValidation) ... ok
test_validate_salary_zero (test_employee_manager.TestEmployeeValidation) ... ok
test_add_and_find (test_employee_repository.TestEmployeeRepository) ... ok
test_duplicate_id (test_employee_repository.TestEmployeeRepository) ... ok
test_get_all (test_employee_repository.TestEmployeeRepository) ... ok
test_remove_and_count (test_employee_repository.TestEmployeeRepository) ... ok
test_remove_nonexistent (test_employee_repository.TestEmployeeRepository) ... ok
test_update_employee (test_employee_repository.TestEmployeeRepository) ... ok

----------------------------------------------------------------------
Ran 17 tests in 0.004s

OK
```

Result: All 17 unit tests passed successfully.

## Day 13 API Automated Tests
Installation command: `pip install httpx`
```bash
python -m unittest -v
```
```text
test_add_employee (test_api.TestEmployeeAPI.test_add_employee) ... ok
test_delete_employee (test_api.TestEmployeeAPI.test_delete_employee) ... ok
test_duplicate_employee (test_api.TestEmployeeAPI.test_duplicate_employee) ... ok
test_empty_name (test_api.TestEmployeeAPI.test_empty_name) ... ok
test_get_all_employees (test_api.TestEmployeeAPI.test_get_all_employees) ... ok
test_get_employee (test_api.TestEmployeeAPI.test_get_employee) ... ok
test_get_missing_employee (test_api.TestEmployeeAPI.test_get_missing_employee) ... ok
test_hello (test_api.TestEmployeeAPI.test_hello) ... ok
test_negative_salary (test_api.TestEmployeeAPI.test_negative_salary) ... ok
test_update_employee (test_api.TestEmployeeAPI.test_update_employee) ... ok
test_attributes (test_employee.TestEmployee.test_attributes) ... ok
test_independent_objects (test_employee.TestEmployee.test_independent_objects) ... ok
test_to_tuple (test_employee.TestEmployee.test_to_tuple) ... ok
test_id_exists_false (test_employee_manager.TestEmployeeValidation.test_id_exists_false) ... ok
test_id_exists_true (test_employee_manager.TestEmployeeValidation.test_id_exists_true) ... ok
test_validate_required_empty (test_employee_manager.TestEmployeeValidation.test_validate_required_empty) ... ok
test_validate_required_valid (test_employee_manager.TestEmployeeValidation.test_validate_required_valid) ... ok
test_validate_salary_invalid (test_employee_manager.TestEmployeeValidation.test_validate_salary_invalid) ... ok
test_validate_salary_negative (test_employee_manager.TestEmployeeValidation.test_validate_salary_negative) ... ok
test_validate_salary_valid (test_employee_manager.TestEmployeeValidation.test_validate_salary_valid) ... ok
test_validate_salary_zero (test_employee_manager.TestEmployeeValidation.test_validate_salary_zero) ... ok
test_add_and_find (test_employee_repository.TestEmployeeRepository.test_add_and_find) ... ok
test_duplicate_id (test_employee_repository.TestEmployeeRepository.test_duplicate_id) ... ok
test_get_all (test_employee_repository.TestEmployeeRepository.test_get_all) ... ok
test_remove_and_count (test_employee_repository.TestEmployeeRepository.test_remove_and_count) ... ok
test_remove_nonexistent (test_employee_repository.TestEmployeeRepository.test_remove_nonexistent) ... ok
test_update_employee (test_employee_repository.TestEmployeeRepository.test_update_employee) ... ok

----------------------------------------------------------------------
Ran 27 tests in 0.811s

OK
```
### Database Safety Verification

- All 27 tests passed successfully.
- Original employees.db SHA256 hash matched before and after testing.
- Test-Path test_employees.db returned False.
- The temporary test database was successfully deleted.
- A StarletteDeprecationWarning appeared, but all tests passed.

## Day 14 Employee Agent Tools Testing

### Test Command

```bash
python -m unittest -v
```

### Test Output

```text
test_add_employee (test_api.TestEmployeeAPI.test_add_employee) ... ok
test_delete_employee (test_api.TestEmployeeAPI.test_delete_employee) ... ok
test_duplicate_employee (test_api.TestEmployeeAPI.test_duplicate_employee) ... ok
test_empty_name (test_api.TestEmployeeAPI.test_empty_name) ... ok
test_get_all_employees (test_api.TestEmployeeAPI.test_get_all_employees) ... ok
test_get_employee (test_api.TestEmployeeAPI.test_get_employee) ... ok
test_get_missing_employee (test_api.TestEmployeeAPI.test_get_missing_employee) ... ok
test_hello (test_api.TestEmployeeAPI.test_hello) ... ok
test_negative_salary (test_api.TestEmployeeAPI.test_negative_salary) ... ok
test_update_employee (test_api.TestEmployeeAPI.test_update_employee) ... ok
test_attributes (test_employee.TestEmployee.test_attributes) ... ok
test_independent_objects (test_employee.TestEmployee.test_independent_objects) ... ok
test_to_tuple (test_employee.TestEmployee.test_to_tuple) ... ok
test_id_exists_false (test_employee_manager.TestEmployeeValidation.test_id_exists_false) ... ok
test_id_exists_true (test_employee_manager.TestEmployeeValidation.test_id_exists_true) ... ok
test_validate_required_empty (test_employee_manager.TestEmployeeValidation.test_validate_required_empty) ... ok
test_validate_required_valid (test_employee_manager.TestEmployeeValidation.test_validate_required_valid) ... ok
test_validate_salary_invalid (test_employee_manager.TestEmployeeValidation.test_validate_salary_invalid) ... ok
test_validate_salary_negative (test_employee_manager.TestEmployeeValidation.test_validate_salary_negative) ... ok
test_validate_salary_valid (test_employee_manager.TestEmployeeValidation.test_validate_salary_valid) ... ok
test_validate_salary_zero (test_employee_manager.TestEmployeeValidation.test_validate_salary_zero) ... ok
test_add_and_find (test_employee_repository.TestEmployeeRepository.test_add_and_find) ... ok
test_duplicate_id (test_employee_repository.TestEmployeeRepository.test_duplicate_id) ... ok
test_get_all (test_employee_repository.TestEmployeeRepository.test_get_all) ... ok
test_remove_and_count (test_employee_repository.TestEmployeeRepository.test_remove_and_count) ... ok
test_remove_nonexistent (test_employee_repository.TestEmployeeRepository.test_remove_nonexistent) ... ok
test_update_employee (test_employee_repository.TestEmployeeRepository.test_update_employee) ... ok
test_count_employees (test_employee_tools.TestEmployeeTools.test_count_employees) ... ok
test_filter_department (test_employee_tools.TestEmployeeTools.test_filter_department) ... ok
test_get_employee (test_employee_tools.TestEmployeeTools.test_get_employee) ... ok
test_get_missing_employee (test_employee_tools.TestEmployeeTools.test_get_missing_employee) ... ok
test_list_employees (test_employee_tools.TestEmployeeTools.test_list_employees) ... ok
test_salary_summary_department (test_employee_tools.TestEmployeeTools.test_salary_summary_department) ... ok
test_salary_summary_empty (test_employee_tools.TestEmployeeTools.test_salary_summary_empty) ... ok
test_tools_schema (test_employee_tools.TestEmployeeTools.test_tools_schema) ... ok

----------------------------------------------------------------------
Ran 35 tests in 0.755s

OK
```

### Employee Tools Test Results

| Test Case | Expected Result | Status |
|---|---|---|
| List employees | Return all 3 employees | Pass |
| Filter department | Return 2 IT employees using lowercase input | Pass |
| Get employee | Return correct employee details | Pass |
| Get missing employee | Return Employee not found error | Pass |
| Count employees | Return count of 3 | Pass |
| Salary summary | Count: 2, Total: 80000, Average: 40000 | Pass |
| Empty salary summary | Count, total and average are zero | Pass |
| Tools schema | All 4 tools contain required schema fields | Pass |

### Test Summary

- Total tests: 35
- Passed: 35
- Failed: 0
- Errors: 0
- New employee tool tests: 8
- Existing tests: 27
- Execution time: 0.755 seconds

### Error Fixed

Initially, five employee tool tests failed because the code used
emp.id instead of emp.emp_id.

The attribute name was corrected in employee_tools.py.
After the correction, all eight employee tool tests passed.

### Database Safety

- Employee tool tests use a temporary test database.
- The original database configuration is restored after each test.
- Temporary directory cleanup is handled in tearDown.
- All four employee tools are read-only.

### Known Warning

A StarletteDeprecationWarning appeared regarding httpx.
This warning did not cause any test failures.

### Final Result

All 35 automated tests passed successfully.