from employee import Employee
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from employee_repository import EmployeeRepository
from employee_manager import validate_required,validate_salary
DB_NAME = "employees.db"

class EmployeeCreate(BaseModel):
    id: str
    name:str
    department: str
    salary: float
class EmployeeUpdate(BaseModel):
    department: str
    salary: float
app = FastAPI(title="Employee API")
@app.get("/hello")
def hello():
    return {"message": "Employee API is running"}

@app.get("/employees")
def get_employees():
    repo = EmployeeRepository(DB_NAME)

    try:
        employees = repo.get_all()

        result = []

        for employee in employees:
            result.append({
                "id": employee.emp_id,
                "name": employee.name,
                "department": employee.department,
                "salary": employee.salary
            })

        return result

    finally:
        repo.close()

@app.post("/employees", status_code=201)
def add_employee(employee: EmployeeCreate):
    repo =EmployeeRepository(DB_NAME)
    try:
        emp_id = validate_required(employee.id)
        name = validate_required(employee.name)
        department = validate_required(employee.department)
        salary = validate_salary(str(employee.salary))

        if repo.find(emp_id) is not None:
            raise HTTPException(
                status_code=409,
                detail= "Employee ID already exists"
            )
        new_employee = Employee(
            emp_id,name,department,salary
        )
        repo.add(new_employee)

        return {
            "message": "Employee added successfully"
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    finally:
        repo.close()

@app.get("/employees/{emp_id}")
def get_employee(emp_id: str):

    repo = EmployeeRepository(DB_NAME)

    try:
        employee = repo.find(emp_id)

        if employee is None:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        return {
            "id": employee.emp_id,
            "name": employee.name,
            "department": employee.department,
            "salary": employee.salary
        }

    finally:
        repo.close()

@app.put("/employees/{emp_id}")
def update_employee(emp_id:str, employee: EmployeeUpdate):
    repo = EmployeeRepository(DB_NAME)

    try:
        existing_employee = repo.find(emp_id)
        if existing_employee is None:
            raise HTTPException(
                status_code=404,
                detail = "Employee not found"
            )
        department = validate_required(employee.department)
        salary = validate_salary(str(employee.salary))

        repo.update(emp_id, department, salary)

        return {
            "message": "Employee updated successfully"
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    finally:
        repo.close()

@app.delete("/employees/{emp_id}")
def delete_employee(emp_id: str):

    repo = EmployeeRepository(DB_NAME)

    try:
        employee = repo.find(emp_id)

        if employee is None:
            raise HTTPException(
                status_code=404,
                detail="Employee not found"
            )

        repo.remove(emp_id)

        return {
            "message": "Employee deleted successfully"
        }

    finally:
        repo.close()