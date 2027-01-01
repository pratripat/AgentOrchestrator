from execution.sandbox_runner import SandboxRunner
from execution.execution_request import ExecutionRequest

def test_run_python_file():
    runner = SandboxRunner()

    request = ExecutionRequest(
        command_name="run_python",
        file="hello.py"
    )

    result = runner.run(
        request=request,
        source_path="output/workspace"
    )

    assert result.success is True
    assert result.exit_code == 0
    assert "Hello from the sandbox!" in result.stdout
    assert "Sum: 30" in result.stdout