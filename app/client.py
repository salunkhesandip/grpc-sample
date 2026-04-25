"""gRPC Employee Service Client"""

import logging

import grpc

try:
    from app.pb2 import employee_pb2, employee_pb2_grpc
except ImportError:
    from pb2 import employee_pb2, employee_pb2_grpc

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class EmployeeClient:
    """Client for EmployeeService"""

    def __init__(self, host: str = "localhost", port: int = 50051):
        """Initialize the client"""
        self.channel = grpc.aio.insecure_channel(f"{host}:{port}")
        self.stub = employee_pb2_grpc.EmployeeServiceStub(self.channel)

    async def create_employee(self, name: str, email: str, department: str, salary: float) -> employee_pb2.EmployeeResponse:
        """Create a new employee"""
        request = employee_pb2.CreateEmployeeRequest(
            name=name,
            email=email,
            department=department,
            salary=salary,
        )
        return await self.stub.CreateEmployee(request)

    async def get_employee(self, employee_id: int) -> employee_pb2.EmployeeResponse:
        """Get an employee by ID"""
        request = employee_pb2.GetEmployeeRequest(id=employee_id)
        return await self.stub.GetEmployee(request)

    async def list_employees(self) -> employee_pb2.ListEmployeesResponse:
        """List all employees"""
        request = employee_pb2.Empty()
        return await self.stub.ListEmployees(request)

    async def update_employee(self, employee_id: int, name: str, email: str, department: str, salary: float) -> employee_pb2.EmployeeResponse:
        """Update an employee"""
        request = employee_pb2.UpdateEmployeeRequest(
            id=employee_id,
            name=name,
            email=email,
            department=department,
            salary=salary,
        )
        return await self.stub.UpdateEmployee(request)

    async def delete_employee(self, employee_id: int) -> employee_pb2.EmployeeResponse:
        """Delete an employee"""
        request = employee_pb2.DeleteEmployeeRequest(id=employee_id)
        return await self.stub.DeleteEmployee(request)

    async def close(self):
        """Close the channel"""
        await self.channel.close()


async def main():
    """Example usage"""
    client = EmployeeClient()

    try:
        # Create employee
        print("\n=== Creating Employee ===")
        create_resp = await client.create_employee("John Doe", "john@example.com", "Engineering", 75000.0)
        print(f"Success: {create_resp.success}")
        print(f"Message: {create_resp.message}")
        print(f"Employee: ID={create_resp.employee.id}, Name={create_resp.employee.name}")

        # Get employee
        print("\n=== Getting Employee ===")
        get_resp = await client.get_employee(1)
        print(f"Success: {get_resp.success}")
        print(f"Employee: {get_resp.employee.name}, Email: {get_resp.employee.email}")

        # List employees
        print("\n=== Listing Employees ===")
        list_resp = await client.list_employees()
        print(f"Total employees: {len(list_resp.employees)}")
        for emp in list_resp.employees:
            print(f"  - ID: {emp.id}, Name: {emp.name}, Department: {emp.department}")

        # Update employee
        print("\n=== Updating Employee ===")
        update_resp = await client.update_employee(1, "John Smith", "john.smith@example.com", "Management", 85000.0)
        print(f"Success: {update_resp.success}")
        print(f"Updated: {update_resp.employee.name}, Salary: {update_resp.employee.salary}")

        # Delete employee
        print("\n=== Deleting Employee ===")
        delete_resp = await client.delete_employee(1)
        print(f"Success: {delete_resp.success}")
        print(f"Message: {delete_resp.message}")

    finally:
        await client.close()


if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
