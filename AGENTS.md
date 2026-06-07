# AGENTS

## Scope

Instructions for AI coding agents working in this repository.

## Stack

- Python 3.12+
- gRPC
- Protocol Buffers
- uv + pytest

## Fast Start

- Install deps: `uv sync --extra dev`
- Generate protobuf stubs: `make generate`
- Run server: `make run-server`
- Run client: `make run-client`
- Run tests: `make test`

## Conventions

- Treat `proto/employee.proto` as the source of truth.
- Regenerate `app/pb2/*.py` after any `.proto` change.
- Keep service logic in `app/server.py`; keep client samples in `app/client.py`.

## References

- [README.md](README.md)
- [Makefile](Makefile)
- [proto/employee.proto](proto/employee.proto)
