import unittest
import os
import api
from fastapi.testclient import TestClient

class TestEmployeeAPI(unittest.TestCase):
    def setUp(self):
        self.original_db = api.DB_NAME
        api.DB_NAME = "test_employees.db"
        if os.path.exists(api.DB_NAME):
            os.remove(api.DB_NAME)

        self.client = TestClient(api.app)

    def tearDown(self):
        self.client.close()

        if os.path.exists("test_employees.db"):
            os.remove("test_employees.db")

        api.DB_NAME = self.original_db

    def test_hello(self):
        response= self.client.get("/hello")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["message"], "Employee API is running")

    def test_add_employee(self):
        employee =  {
            "id" : "101",
            "name" : "ravi",
            "department" : "it",
            "salary" : 25000

        }
        response = self.client.post("/employees", json=employee)
        self.assertEqual(response.status_code, 201)

    def test_duplicate_employee(self):
        employee =  {
                    "id" : "101",
                    "name" : "ravi",
                    "department" : "it",
                    "salary" : 25000

                }
        response1 = self.client.post("/employees", json=employee)
        self.assertEqual(response1.status_code, 201)

    def test_duplicate_employee(self):
        employee = {
            "id": "101",
            "name": "ravi",
            "department": "it",
            "salary": 25000
        }

        response1 = self.client.post("/employees", json=employee)
        self.assertEqual(response1.status_code, 201)

        response2 = self.client.post("/employees", json=employee)
        self.assertEqual(response2.status_code, 409)

    def test_negative_salary(self):
        employee = {
            "id": "101",
            "name": "ravi",
            "department": "it",
            "salary": -5000
        }

        response = self.client.post("/employees", json=employee)
        self.assertEqual(response.status_code, 400)

    def test_empty_name(self):
        employee = {
                    "id": "101",
                    "name": "",
                    "department": "it",
                    "salary": 25000
                }
        response = self.client.post("/employees", json=employee)
        self.assertEqual(response.status_code, 400)

    def test_get_employee(self):
        employee = {
                    "id": "101",
                    "name": "ravi",
                    "department": "it",
                    "salary": 25000
                        }
        self.client.post("/employees", json=employee)
        response = self.client.get("/employees/101")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["name"], "ravi")

    def test_get_missing_employee(self):
        response = self.client.get("/employees/999")
        self.assertEqual(response.status_code, 404)

    def test_update_employee(self):
        employee = {
            "id": "101",
            "name": "ravi",
            "department": "it",
            "salary": 25000
        }

        self.client.post("/employees", json=employee)

        updated_employee = {
            "department": "HR",
            "salary": 45000
        }

        response = self.client.put("/employees/101", json=updated_employee)
        self.assertEqual(response.status_code, 200)

        get_response = self.client.get("/employees/101")
        self.assertEqual(get_response.status_code, 200)
        self.assertEqual(get_response.json()["salary"], 45000)

    def test_delete_employee(self):
        employee = {
            "id": "101",
            "name": "ravi",
            "department": "it",
            "salary": 25000
        }

        self.client.post("/employees", json=employee)

        response = self.client.delete("/employees/101")
        self.assertEqual(response.status_code, 200)

        get_response = self.client.get("/employees/101")
        self.assertEqual(get_response.status_code, 404)

    def test_get_all_employees(self):
        employee1 = {
            "id": "101",
            "name": "ravi",
            "department": "IT",
            "salary": 25000
        }

        employee2 = {
            "id": "102",
            "name": "kiran",
            "department": "HR",
            "salary": 30000
        }

        self.client.post("/employees", json=employee1)
        self.client.post("/employees", json=employee2)

        response = self.client.get("/employees")
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(response.json(), list)
        self.assertEqual(len(response.json()), 2)