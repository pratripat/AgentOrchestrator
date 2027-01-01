import pytest
from pydantic import ValidationError

from execution.execution_request import ExecutionRequest
from execution.execution_result import ExecutionResult

def test_valid_execution_request():
    request = ExecutionRequest(
        command_name="run_python",
        file="hello.py"
    )

    assert request.command_name == "run_python"
    assert request.file == "hello.py"

def test_invalid_command():
    with pytest.raises(ValidationError):
        ExecutionRequest(
            command_name="delete",
            file="hello.py"
        )

def test_execution_result():
    result = ExecutionResult(
        success=True,
        exit_code=0,
        stdout="Hello"
    )

    assert result.success == True
    assert result.exit_code == 0
    assert result.stdout == "Hello"