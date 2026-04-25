"""Tests for EmployeeService"""

import pytest
import grpc
from grpc.aio import AioRpcError

try:
    from app.pb2 import employee_pb2, employee_pb2_grpc
    from app.server import EmployeeServicer
except ImportError:
    from pb2 import employee_pb2, employee_pb2_grpc
    from server import EmployeeServicer


@pytest.fixture
def servicer():
    """Create a servicer instance for testing"""
    return EmployeeServicer()


class MockContext:
    """Mock gRPC ServicerContext"""

    def __init__(self):
        self.code = None
        self.details = None

    def set_code(self, code):
        self.code = code

    def set_details(self, details):
        self.details = details


def test_create_employee(servicer):
    """Test creating an employee"""
    context = MockContext()
    request = employee_pb2.CreateEmployeeRequest(
        name="Alice Johnson",
        email="alice@example.com",
        department="Engineering",
        salary=80000.0,
    )

    response = servicer.CreateEmployee(request, context)

    assert response.success is True
    assert response.message == "Employee Alice Johnson created successfully"
    assert response.employee.id == 1
    assert response.employee.name == "Alice Johnson"
    assert response.employee.email == "alice@example.com"
    assert response.employee.department == "Engineering"
    assert response.employee.salary == 80000.0


def test_get_employee(servicer):
    """Test getting an employee"""
    context = MockContext()

    # Create an employee first
    create_request = employee_pb2.CreateEmployeeRequest(
        name="Bob Smith",
        email="bob@example.com",
        department="Sales",
        salary=70000.0,
    )
    servicer.CreateEmployee(create_request, context)

    # Get the employee
    get_request = employee_pb2.GetEmployeeRequest(id=1)
    response = servicer.GetEmployee(get_request, context)

    assert response.success is True
    assert response.employee.name == "Bob Smith"
    assert response.employee.email == "bob@example.com"


def test_get_nonexistent_employee(servicer):
    """Test getting a nonexistent employee"""
    context = MockContext()
    request = employee_pb2.GetEmployeeRequest(id=999)

    response = servicer.GetEmployee(request, context)

    assert response.success is False
    assert context.code == grpc.StatusCode.NOT_FOUND


def test_list_employees(servicer):
    """Test listing employees"""
    context = MockContext()

    # Create multiple employees
    for i in range(3):
        request = employee_pb2.CreateEmployeeRequest(
            name=f"Employee {i}",
            email=f"emp{i}@example.com",
            department="Engineering",
            salary=75000.0,
        )
        servicer.CreateEmployee(request, context)

    # List employees
    list_request = employee_pb2.Empty()
    response = servicer.ListEmployees(list_request, context)

    assert len(response.employees) == 3
    assert response.employees[0].name == "Employee 0"
    assert response.employees[1].name == "Employee 1"
    assert response.employees[2].name == "Employee 2"


def test_update_employee(servicer):
    """Test updating an employee"""
    context = MockContext()

    # Create an employee first
    create_request = employee_pb2.CreateEmployeeRequest(
        name="Charlie Brown",
        email="charlie@example.com",
        department="Engineering",
        salary=70000.0,
    )
    servicer.CreateEmployee(create_request, context)

    # Update the employee
    update_request = employee_pb2.UpdateEmployeeRequest(
        id=1,
        name="Charles Brown",
        email="charles@example.com",
        department="Management",
        salary=90000.0,
    )
    response = servicer.UpdateEmployee(update_request, context)

    assert response.success is True
    assert response.employee.name == "Charles Brown"
    assert response.employee.department == "Management"
    assert response.employee.salary == 90000.0


def test_delete_employee(servicer):
    """Test deleting an employee"""
    context = MockContext()

    # Create an employee first
    create_request = employee_pb2.CreateEmployeeRequest(
        name="Diana Prince",
        email="diana@example.com",
        department="Engineering",
        salary=75000.0,
    )
    servicer.CreateEmployee(create_request, context)

    # Delete the employee
    delete_request = employee_pb2.DeleteEmployeeRequest(id=1)
    response = servicer.DeleteEmployee(delete_request, context)

    assert response.success is True

    # Verify employee is deleted
    get_request = employee_pb2.GetEmployeeRequest(id=1)
    get_response = servicer.GetEmployee(get_request, context)
    assert get_response.success is False
