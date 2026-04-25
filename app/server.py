"""gRPC Employee Service Server"""

import logging
from typing import Dict
from concurrent import futures

import grpc

# Import generated protobuf messages
# Note: Run `python -m grpc_tools.protoc -I./proto --python_out=./app/pb2 --grpc_python_out=./app/pb2 ./proto/employee.proto`
# to generate these files

try:
    from app.pb2 import employee_pb2, employee_pb2_grpc
except ImportError:
    # Fallback import path
    from pb2 import employee_pb2, employee_pb2_grpc

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class EmployeeServicer(employee_pb2_grpc.EmployeeServiceServicer):
    """Implementation of EmployeeService"""

    def __init__(self):
        # In-memory data store for demo purposes
        self.employees: Dict[int, employee_pb2.Employee] = {}
        self.next_id = 1

    def CreateEmployee(self, request: employee_pb2.CreateEmployeeRequest, context: grpc.ServicerContext) -> employee_pb2.EmployeeResponse:
        """Create a new employee"""
        try:
            employee_id = self.next_id
            self.next_id += 1

            employee = employee_pb2.Employee(
                id=employee_id,
                name=request.name,
                email=request.email,
                department=request.department,
                salary=request.salary,
            )

            self.employees[employee_id] = employee
            logger.info(f"Created employee {employee_id}: {request.name}")

            return employee_pb2.EmployeeResponse(
                success=True,
                message=f"Employee {request.name} created successfully",
                employee=employee,
            )
        except Exception as e:
            logger.error(f"Error creating employee: {str(e)}")
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(f"Error creating employee: {str(e)}")
            return employee_pb2.EmployeeResponse(success=False, message=str(e))

    def GetEmployee(self, request: employee_pb2.GetEmployeeRequest, context: grpc.ServicerContext) -> employee_pb2.EmployeeResponse:
        """Get an employee by ID"""
        try:
            if request.id not in self.employees:
                context.set_code(grpc.StatusCode.NOT_FOUND)
                context.set_details(f"Employee with ID {request.id} not found")
                return employee_pb2.EmployeeResponse(success=False, message="Employee not found")

            employee = self.employees[request.id]
            return employee_pb2.EmployeeResponse(success=True, message="Employee found", employee=employee)
        except Exception as e:
            logger.error(f"Error getting employee: {str(e)}")
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(f"Error getting employee: {str(e)}")
            return employee_pb2.EmployeeResponse(success=False, message=str(e))

    def ListEmployees(self, request: employee_pb2.Empty, context: grpc.ServicerContext) -> employee_pb2.ListEmployeesResponse:
        """List all employees"""
        try:
            employees = list(self.employees.values())
            return employee_pb2.ListEmployeesResponse(employees=employees)
        except Exception as e:
            logger.error(f"Error listing employees: {str(e)}")
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(f"Error listing employees: {str(e)}")
            return employee_pb2.ListEmployeesResponse(employees=[])

    def UpdateEmployee(self, request: employee_pb2.UpdateEmployeeRequest, context: grpc.ServicerContext) -> employee_pb2.EmployeeResponse:
        """Update an employee"""
        try:
            if request.id not in self.employees:
                context.set_code(grpc.StatusCode.NOT_FOUND)
                context.set_details(f"Employee with ID {request.id} not found")
                return employee_pb2.EmployeeResponse(success=False, message="Employee not found")

            employee = self.employees[request.id]
            employee.name = request.name
            employee.email = request.email
            employee.department = request.department
            employee.salary = request.salary

            logger.info(f"Updated employee {request.id}: {request.name}")

            return employee_pb2.EmployeeResponse(
                success=True,
                message=f"Employee {request.id} updated successfully",
                employee=employee,
            )
        except Exception as e:
            logger.error(f"Error updating employee: {str(e)}")
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(f"Error updating employee: {str(e)}")
            return employee_pb2.EmployeeResponse(success=False, message=str(e))

    def DeleteEmployee(self, request: employee_pb2.DeleteEmployeeRequest, context: grpc.ServicerContext) -> employee_pb2.EmployeeResponse:
        """Delete an employee"""
        try:
            if request.id not in self.employees:
                context.set_code(grpc.StatusCode.NOT_FOUND)
                context.set_details(f"Employee with ID {request.id} not found")
                return employee_pb2.EmployeeResponse(success=False, message="Employee not found")

            employee = self.employees.pop(request.id)
            logger.info(f"Deleted employee {request.id}: {employee.name}")

            return employee_pb2.EmployeeResponse(
                success=True,
                message=f"Employee {request.id} deleted successfully",
                employee=employee,
            )
        except Exception as e:
            logger.error(f"Error deleting employee: {str(e)}")
            context.set_code(grpc.StatusCode.INTERNAL)
            context.set_details(f"Error deleting employee: {str(e)}")
            return employee_pb2.EmployeeResponse(success=False, message=str(e))


def serve(port: int = 50051):
    """Start the gRPC server"""
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    employee_pb2_grpc.add_EmployeeServiceServicer_to_server(EmployeeServicer(), server)
    server.add_insecure_port(f"[::]:{port}")
    server.start()
    logger.info(f"Server started on port {port}")
    try:
        server.wait_for_termination()
    except KeyboardInterrupt:
        logger.info("Shutting down server...")
        server.stop(0)


if __name__ == "__main__":
    serve()
