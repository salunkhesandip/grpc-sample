# gRPC Sample - Employee Service

A sample gRPC service demonstrating a complete CRUD API for employee management using Python.

## Project Structure

```
grpc-sample/
├── app/
│   ├── __init__.py
│   ├── server.py          # gRPC server implementation
│   ├── client.py          # gRPC client example
│   └── pb2/
│       └── __init__.py
├── proto/
│   └── employee.proto     # Protocol Buffer definitions
├── tests/
│   ├── __init__.py
│   └── test_employee_service.py
├── pyproject.toml         # Project configuration
└── README.md
```

## Setup

### Prerequisites

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) — install with:
  ```bash
  # Windows (PowerShell)
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

  # macOS / Linux
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```

### Installation

1. Clone or download the project

2. Create a virtual environment (optional but recommended):
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install uv (if not already installed):
   ```bash
   # Windows (PowerShell)
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

   # macOS / Linux
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

4. Sync dependencies:
   ```bash
   uv sync --extra dev
   ```

5. Generate gRPC code from proto files:
   ```bash
   uv run python -m grpc_tools.protoc -I./proto --python_out=./app/pb2 --grpc_python_out=./app/pb2 ./proto/employee.proto
   ```

   **Note**: If you regenerate the proto files, you may need to fix the imports in `app/pb2/employee_pb2_grpc.py`. Change `import employee_pb2` to `from . import employee_pb2` to use relative imports.

## Running the Server

```bash
uv run python -m app.server
```

The server will start on `localhost:50051`

**Important**: This is a gRPC server (uses HTTP/2 with binary Protocol Buffers), not a REST API. You cannot access it with a web browser. Use the gRPC client instead (see next section).

## Using the Client

### Testing the Server

1. In one terminal, start the server:
   ```bash
   uv run python -m app.server
   ```

2. In another terminal, run the example client:
   ```bash
   uv run python -m app.client
   ```

   The client will create, list, and delete employees on the running server.

### Using the Client Programmatically

You can also use the client in your own Python code:

```python
import asyncio
from app.client import EmployeeClient

async def main():
    client = EmployeeClient()
    
    # Create employee
    response = await client.create_employee(
        "John Doe",
        "john@example.com",
        "Engineering",
        75000.0
    )
    print(f"Created: {response.employee.name}")
    
    # List employees
    employees = await client.list_employees()
    print(f"Total: {len(employees.employees)}")
    
    await client.close()

asyncio.run(main())
```

## Running Tests

```bash
uv run pytest
```

Run with verbose output:

```bash
uv run pytest -v
```

Run specific test:

```bash
uv run pytest tests/test_employee_service.py::test_create_employee -v
```

## API Operations

### CreateEmployee
Creates a new employee
- **Input**: name, email, department, salary
- **Output**: Employee object with assigned ID

### GetEmployee
Retrieves an employee by ID
- **Input**: employee ID
- **Output**: Employee object

### ListEmployees
Lists all employees
- **Input**: None
- **Output**: List of Employee objects

### UpdateEmployee
Updates an existing employee
- **Input**: ID, name, email, department, salary
- **Output**: Updated Employee object

### DeleteEmployee
Deletes an employee
- **Input**: employee ID
- **Output**: Deleted Employee object

## Understanding the Code

### Proto File (`proto/employee.proto`)

Defines the message types and service interface:

- **Messages**: Employee, CreateEmployeeRequest, GetEmployeeRequest, etc.
- **Service**: EmployeeService with 5 RPC methods

### Server (`app/server.py`)

Implements the EmployeeService with:
- In-memory data store (for demo purposes)
- Error handling and logging
- gRPC status codes for different scenarios

### Client (`app/client.py`)

Provides an async Python client interface to call gRPC methods

### Tests (`tests/test_employee_service.py`)

Unit tests for all service operations using a mock context

## Dependencies

- **grpcio**: gRPC framework
- **grpcio-tools**: Tools for generating code from proto files
- **protobuf**: Protocol Buffer runtime
- **pytest**: Testing framework
- **pytest-asyncio**: Async test support

## Key Differences from FastAPI Sample

| Feature | FastAPI | gRPC |
|---------|---------|------|
| Protocol | HTTP/REST | Binary (HTTP/2) |
| Data Format | JSON | Protocol Buffers |
| Code Generation | Manual | Auto-generated from .proto |
| Performance | Good | Very Fast (binary protocol) |
| Type Safety | Runtime validation | Compile-time |
| Tooling | General HTTP tools | gRPC-specific tools |

## Next Steps

1. **Persistence**: Replace in-memory store with a database (PostgreSQL, MongoDB, etc.)
2. **Authentication**: Add gRPC interceptors for authentication
3. **Streaming**: Implement bidirectional streaming for real-time updates
4. **Deployment**: Deploy to Kubernetes or Cloud Run
5. **Load Testing**: Use ghz for gRPC load testing
6. **Monitoring**: Add observability with OpenTelemetry

## Resources

- [gRPC Python Documentation](https://grpc.io/docs/languages/python/)
- [Protocol Buffers Guide](https://developers.google.com/protocol-buffers)
- [gRPC Best Practices](https://grpc.io/docs/guides/performance-best-practices/)
