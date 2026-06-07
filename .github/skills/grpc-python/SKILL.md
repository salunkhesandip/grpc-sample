---
name: grpc-python
description: "gRPC Python skill. Use when modifying proto definitions, regenerating stubs, writing gRPC server handlers, client stubs, or pytest tests in this project. Covers proto-first workflow, pb2 code generation, servicer patterns, and async client usage."
argument-hint: "Describe the task (e.g., 'add proto message', 'implement new RPC method', 'write gRPC test')"
---

# gRPC Python Development

## When to Use
- Adding or editing messages/services in `proto/employee.proto`
- Regenerating `app/pb2/*.py` stubs with `make generate`
- Implementing new RPC methods in `app/server.py`
- Adding client calls in `app/client.py`
- Writing pytest tests for gRPC service methods

## Procedure

1. Start with `proto/employee.proto` — it is the source of truth
2. After any `.proto` change run `make generate` before editing Python
3. Load the relevant reference file below
4. Keep servicer methods focused: validate request, apply logic, return response
5. Update or add a test in `tests/`

## References

| Domain | Reference |
|--------|-----------|
| Proto definition conventions | [proto.md](./references/proto.md) |
| Server servicer patterns | [server.md](./references/server.md) |
| Client stub usage | [client.md](./references/client.md) |
| Testing gRPC servicers | [testing.md](./references/testing.md) |
