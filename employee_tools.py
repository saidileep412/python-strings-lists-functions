
from employee_repository import EmployeeRepository

DB_NAME = "employees.db"


def list_employees(department: str | None = None) -> list[dict]:
    """Return all employees or filter them by department."""
    repo = EmployeeRepository(DB_NAME)

    try:
        employees = repo.get_all()
        result = []

        for emp in employees:
            if department is None or emp.department.lower() == department.lower():
                result.append({
                    "id": emp.emp_id,
                    "name": emp.name,
                    "department": emp.department,
                    "salary": emp.salary
                })

        return result
    finally:
        repo.close()


def get_employee(emp_id: str) -> dict:
    """Return one employee by ID."""
    repo = EmployeeRepository(DB_NAME)

    try:
        emp = repo.find(emp_id)

        if emp is None:
            return {"error": "Employee not found"}

        return {
            "id": emp.emp_id,
            "name": emp.name,
            "department": emp.department,
            "salary": emp.salary
        }
    finally:
        repo.close()


def count_employees() -> dict:
    """Return the total number of employees."""
    return {"count": len(list_employees())}


def salary_summary(department: str | None = None) -> dict:
    """Return employee count, total salary and average salary."""
    employees = list_employees(department)

    count = len(employees)
    total = sum(emp["salary"] for emp in employees)
    average = total / count if count > 0 else 0

    return {
        "count": count,
        "total": total,
        "average": average
    }


TOOLS = [
    {
        "name": "list_employees",
        "description": "List all employees or filter by department",
        "input_schema": {
            "type": "object",
            "properties": {
                "department": {"type": "string"}
            },
            "required": []
        }
    },
    {
        "name": "get_employee",
        "description": "Get one employee by ID",
        "input_schema": {
            "type": "object",
            "properties": {
                "emp_id": {"type": "string"}
            },
            "required": ["emp_id"]
        }
    },
    {
        "name": "count_employees",
        "description": "Count all employees",
        "input_schema": {
            "type": "object",
            "properties": {},
            "required": []
        }
    },
    {
        "name": "salary_summary",
        "description": "Get salary summary for all employees or a department",
        "input_schema": {
            "type": "object",
            "properties": {
                "department": {"type": "string"}
            },
            "required": []
        }
    }
]
