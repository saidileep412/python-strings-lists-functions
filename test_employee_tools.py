import unittest
import os
import tempfile

import employee_tools
from employee import Employee
from employee_repository import EmployeeRepository

class TestEmployeeTools(unittest.TestCase):
    def setUp(self):
        self.original_db = employee_tools.DB_NAME
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_db = os.path.join(
            self.temp_dir.name, "test_employee_tools.db"
        )
        employee_tools.DB_NAME = self.test_db
        repo = EmployeeRepository(self.test_db)

        try:
            repo.add(Employee("101", "Ravi", "IT", 30000))
            repo.add(Employee("102", "Kiran", "HR", 40000))
            repo.add(Employee("103", "Rahul", "IT", 50000))
        finally:
            repo.close()

    def tearDown(self):
        employee_tools.DB_NAME = self.original_db
        self.temp_dir.cleanup()

    def test_list_employees(self):
        result = employee_tools.list_employees()
        self.assertEqual(len(result), 3)

    def test_filter_department(self):
        result = employee_tools.list_employees("it")

        self.assertEqual(len(result), 2)

        for emp in result:
            self.assertEqual(emp["department"], "IT")

    def test_get_employee(self):
        result = employee_tools.get_employee("101")
        self.assertEqual(result["name"], "Ravi")
        self.assertEqual(result["salary"], 30000)

    def test_get_missing_employee(self):
        result = employee_tools.get_employee("999")
        self.assertEqual(result, {
            "error": "Employee not found"
        })

    def test_count_employees(self):
        result = employee_tools.count_employees()
        self.assertEqual(result["count"], 3)

    def test_salary_summary_department(self):
        result = employee_tools.salary_summary("IT")

        self.assertEqual(result["count"], 2)
        self.assertEqual(result["total"], 80000)
        self.assertEqual(result["average"], 40000)

    def test_salary_summary_empty(self):
        result = employee_tools.salary_summary("Finance")

        self.assertEqual(result["count"], 0)
        self.assertEqual(result["total"], 0)
        self.assertEqual(result["average"], 0)

    def test_tools_schema(self):
        self.assertEqual(len(employee_tools.TOOLS), 4)

        for tool in employee_tools.TOOLS:
            self.assertIn("name", tool)
            self.assertIn("description", tool)
            self.assertIn("input_schema", tool)

if __name__ == "__main__":
    unittest.main()