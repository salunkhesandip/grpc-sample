# Proto Definition Conventions

## File
`proto/employee.proto`

## Template

```protobuf
syntax = "proto3";
package employee;

// Domain message
message Employee {
    int32  id         = 1;
    string name       = 2;
    string email      = 3;
    string department = 4;
    double salary     = 5;
}

// Request messages
message CreateEmployeeRequest {
    string name       = 1;
    string email      = 2;
    string department = 3;
    double salary     = 4;
}

message GetEmployeeRequest {
    int32 id = 1;
}

// Response wrapper
message EmployeeResponse {
    Employee employee = 1;
}

// Service definition
service EmployeeService {
    rpc CreateEmployee (CreateEmployeeRequest) returns (EmployeeResponse);
    rpc GetEmployee    (GetEmployeeRequest)    returns (EmployeeResponse);
    rpc ListEmployees  (ListEmployeesRequest)  returns (EmployeeListResponse);
}
```

## Rules

- After any change to the `.proto` file, run `make generate` before editing Python code.
- Generated files (`app/pb2/*.py`) are checked into the repo — commit them after regeneration.
- Field numbers must never be reused or renumbered in existing messages.
- Use `int32` for IDs; `double` for monetary/float values; `string` for all text.
- Request and response messages are separate types — do not reuse the domain message directly.
