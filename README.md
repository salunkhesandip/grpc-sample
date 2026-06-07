# gRPC Sample - Employee Service

This repository contains a small Python gRPC service for employee CRUD operations. The service contract lives in `proto/employee.proto`, the server keeps employee records in memory, and the sample client exercises the API over gRPC.

## What This Repo Includes

- Unary gRPC CRUD operations for employees
- Protocol Buffer schema plus checked-in generated Python stubs
- A synchronous server implementation and an async client example
- Pytest coverage for the core service behavior

## Project Layout

```
grpc-sample/
├── app/
│   ├── client.py              # Async example client
│   ├── server.py              # EmployeeService implementation and server bootstrap
│   └── pb2/
│       ├── employee_pb2.py
│       └── employee_pb2_grpc.py
├── proto/
│   └── employee.proto         # Source of truth for messages and RPCs
├── tests/
│   └── test_employee_service.py
├── Makefile                   # Convenience targets
└── pyproject.toml             # Dependencies and pytest config
```

## Requirements

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) for dependency management and command execution
- Optional: `make` if you want to use the helper targets from the Makefile

Install `uv` if needed:

```bash
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Quick Start

1. Install dependencies:

```bash
uv sync --extra dev
```

2. Regenerate stubs if you change `proto/employee.proto`:

```bash
uv run python -m grpc_tools.protoc -I./proto --python_out=./app/pb2 --grpc_python_out=./app/pb2 ./proto/employee.proto
```

3. Start the server on `localhost:50051`:

```bash
uv run python -m app.server
```

4. In another terminal, run the example client:

```bash
uv run python -m app.client
```

5. Run the tests:

```bash
uv run pytest -v
```

## Makefile Shortcuts

If you already have `make` available, the repository also exposes shortcuts:

```bash
make install
make generate
make run-server
make run-client
make test
```

These targets call the same underlying Python entry points, but they rely on `pip`, `python`, and `pytest` being available on your `PATH`.

## Service Contract

The `EmployeeService` defined in `proto/employee.proto` exposes five unary RPCs:

| RPC | Request | Response | Notes |
| --- | --- | --- | --- |
| `CreateEmployee` | `CreateEmployeeRequest` | `EmployeeResponse` | Creates a new employee and assigns an ID |
| `GetEmployee` | `GetEmployeeRequest` | `EmployeeResponse` | Returns `NOT_FOUND` when the ID does not exist |
| `ListEmployees` | `Empty` | `ListEmployeesResponse` | Returns all employees in insertion order |
| `UpdateEmployee` | `UpdateEmployeeRequest` | `EmployeeResponse` | Replaces all mutable employee fields |
| `DeleteEmployee` | `DeleteEmployeeRequest` | `EmployeeResponse` | Removes and returns the deleted employee |

The employee model contains these fields:

- `id`
- `name`
- `email`
- `department`
- `salary`

## Running and Using the Client

The sample client in `app/client.py` uses `grpc.aio` and demonstrates the full CRUD sequence against a running server:

- create an employee
- fetch the employee by ID
- list all employees
- update the employee
- delete the employee

You can also import the client into your own async code:

```python
import asyncio
from app.client import EmployeeClient


async def main() -> None:
    client = EmployeeClient()
    try:
        created = await client.create_employee(
            "John Doe",
            "john@example.com",
            "Engineering",
            75000.0,
        )
        print(created.employee.id)

        employees = await client.list_employees()
        print(len(employees.employees))
    finally:
        await client.close()


asyncio.run(main())
```

## Testing Strategy

The tests in `tests/test_employee_service.py` instantiate `EmployeeServicer` directly and use a lightweight mock gRPC context to verify:

- successful CRUD flows
- not-found behavior for missing employees
- response payload contents
- gRPC status handling for error cases

Run a single test with:

```bash
uv run pytest tests/test_employee_service.py::test_create_employee -v
```

## Implementation Notes

- `proto/employee.proto` is the source of truth for the wire contract.
- Generated files live in `app/pb2/` and are already checked in.
- The server uses an in-memory `dict[int, Employee]`, so data is lost when the process stops.
- This is a gRPC service, not a REST API, so a browser request to `http://localhost:50051` is not a valid way to test it.

## Troubleshooting

- If you change the proto, regenerate the stubs before running the server or tests.
- If generated-code and runtime versions drift, re-run `uv sync --extra dev` and regenerate the stubs.
- If the client cannot connect, verify the server is running on port `50051`.

## Resources

- [gRPC Python Documentation](https://grpc.io/docs/languages/python/)
- [Protocol Buffers Guide](https://protobuf.dev/)
- [grpcurl](https://github.com/fullstorydev/grpcurl) for manual gRPC calls
