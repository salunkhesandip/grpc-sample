# gRPC Server Servicer Patterns

## Location
`app/server.py`

## Servicer Template

```python
import grpc
from app.pb2 import employee_pb2, employee_pb2_grpc


class EmployeeServicer(employee_pb2_grpc.EmployeeServiceServicer):

    def __init__(self):
        self._employees: dict[int, employee_pb2.Employee] = {}
        self._next_id: int = 1

    def CreateEmployee(
        self,
        request: employee_pb2.CreateEmployeeRequest,
        context: grpc.ServicerContext,
    ) -> employee_pb2.EmployeeResponse:
        emp_id = self._next_id
        self._next_id += 1
        employee = employee_pb2.Employee(
            id=emp_id,
            name=request.name,
            email=request.email,
            department=request.department,
            salary=request.salary,
        )
        self._employees[emp_id] = employee
        return employee_pb2.EmployeeResponse(employee=employee)

    def GetEmployee(
        self,
        request: employee_pb2.GetEmployeeRequest,
        context: grpc.ServicerContext,
    ) -> employee_pb2.EmployeeResponse:
        employee = self._employees.get(request.id)
        if employee is None:
            context.abort(grpc.StatusCode.NOT_FOUND, f"Employee {request.id} not found")
        return employee_pb2.EmployeeResponse(employee=employee)
```

## Server Startup

```python
async def serve():
    server = grpc.aio.server()
    employee_pb2_grpc.add_EmployeeServiceServicer_to_server(EmployeeServicer(), server)
    server.add_insecure_port("[::]:50051")
    await server.start()
    await server.wait_for_termination()
```

## Rules

- Use `context.abort(StatusCode, message)` for client errors — never raise plain exceptions.
- Keep servicer methods focused: validate → apply logic → return proto response.
- State (in-memory store) lives in the servicer instance; use thread-safe structures if concurrent.
- Use `grpc.aio` for async server; `grpc` (sync) only for simple scripts.
