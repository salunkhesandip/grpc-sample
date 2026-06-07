# Testing gRPC Servicers

## Strategy
Test the servicer directly (unit) using a mock `grpc.ServicerContext`, or test end-to-end by starting an in-process server.

## Unit Test (direct servicer call)

```python
import pytest
from unittest.mock import MagicMock
from app.server import EmployeeServicer
from app.pb2 import employee_pb2


@pytest.fixture
def servicer():
    return EmployeeServicer()


@pytest.fixture
def context():
    ctx = MagicMock()
    ctx.abort.side_effect = Exception("aborted")
    return ctx


class TestCreateEmployee:
    def test_creates_and_returns_employee(self, servicer, context):
        request = employee_pb2.CreateEmployeeRequest(
            name="Alice", email="alice@example.com",
            department="Engineering", salary=70_000.0,
        )
        response = servicer.CreateEmployee(request, context)
        assert response.employee.name == "Alice"
        assert response.employee.id == 1

    def test_auto_increments_id(self, servicer, context):
        req = lambda name: employee_pb2.CreateEmployeeRequest(
            name=name, email=f"{name}@x.com", department="IT", salary=1.0
        )
        r1 = servicer.CreateEmployee(req("A"), context)
        r2 = servicer.CreateEmployee(req("B"), context)
        assert r2.employee.id == r1.employee.id + 1


class TestGetEmployee:
    def test_returns_404_for_missing(self, servicer, context):
        request = employee_pb2.GetEmployeeRequest(id=999)
        with pytest.raises(Exception, match="aborted"):
            servicer.GetEmployee(request, context)
```

## Rules

- Mock `context.abort` to raise an exception so tests can assert it was called.
- Reset servicer state per test using a fresh `@pytest.fixture`.
- Do not start a real gRPC server in unit tests — call servicer methods directly.
- For integration tests, use `grpc.aio` with a real in-process server bound to a random port.
