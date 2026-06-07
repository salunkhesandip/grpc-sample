# gRPC Client Stub Usage

## Location
`app/client.py`

## Async Client Template

```python
import grpc
from app.pb2 import employee_pb2, employee_pb2_grpc


class EmployeeClient:

    def __init__(self, host: str = "localhost", port: int = 50051):
        self.channel = grpc.aio.insecure_channel(f"{host}:{port}")
        self.stub = employee_pb2_grpc.EmployeeServiceStub(self.channel)

    async def create_employee(
        self, name: str, email: str, department: str, salary: float
    ) -> employee_pb2.Employee:
        request = employee_pb2.CreateEmployeeRequest(
            name=name, email=email, department=department, salary=salary
        )
        response = await self.stub.CreateEmployee(request)
        return response.employee

    async def get_employee(self, emp_id: int) -> employee_pb2.Employee:
        request = employee_pb2.GetEmployeeRequest(id=emp_id)
        response = await self.stub.GetEmployee(request)
        return response.employee

    async def close(self):
        await self.channel.close()
```

## Rules

- Always close the channel when done (`await client.close()`); use as async context manager when possible.
- Catch `grpc.aio.AioRpcError` for server-side status codes (e.g., `NOT_FOUND`, `INVALID_ARGUMENT`).
- Pass `insecure_channel` only for local dev; use TLS credentials for production.
