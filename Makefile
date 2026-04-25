# gRPC Sample Build Helper

.PHONY: help install generate run-server run-client test clean

help:
	@echo "gRPC Sample - Available Commands:"
	@echo "  make install     - Install dependencies"
	@echo "  make generate    - Generate gRPC code from proto files"
	@echo "  make run-server  - Run the gRPC server"
	@echo "  make run-client  - Run the client example"
	@echo "  make test        - Run tests"
	@echo "  make clean       - Remove generated files"

install:
	pip install -e ".[dev]"

generate:
	python -m grpc_tools.protoc -I./proto --python_out=./app/pb2 --grpc_python_out=./app/pb2 ./proto/employee.proto
	@echo "Generated gRPC code from proto files"

run-server:
	python -m app.server

run-client:
	python -m app.client

test:
	pytest -v

clean:
	rm -rf app/pb2/employee_pb2.py app/pb2/employee_pb2_grpc.py
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
