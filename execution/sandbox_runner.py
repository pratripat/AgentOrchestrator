from pathlib import Path
import tempfile
import shutil
import subprocess

from .command_registry import CommandRegistry
from .execution_result import ExecutionResult

class SandboxRunner:
    def __init__(self, runtime="podman"):
        self.runtime = runtime
        self.registry = CommandRegistry()

    def run(self, request, source_path):
        config = self.registry.get_command(request.command_name)
        
        source_path = Path(source_path).resolve()

        # making sure that it is a folder
        if not source_path.is_dir():
            raise ValueError("Invalid workspace directory")

        filename = Path(request.file)

        # so it doesn't try to access files beyond the folder
        if filename.is_absolute() or ".." in filename.parts:
            raise ValueError("Invalid file path")

        # only python
        if filename.suffix != ".py":
            raise ValueError("Only Python files are allowed")

        source_file = (source_path / filename).resolve()

        # final making sure
        if not source_file.is_relative_to(source_path):
            raise ValueError("File escapes workspace")

        if not source_file.is_file():
            raise FileNotFoundError(f"File not found: {filename}")

        temp_dir = Path(tempfile.mkdtemp(prefix="orchestrator_"))
        workspace = temp_dir / "workspace"

        try:
            shutil.copytree(source_path, workspace)

            execution_command = [
                config["executable"],
                str(filename)
            ]

            container_command = [
                self.runtime, "run",
                "--rm",
                "--network", "none",
                "--read-only",
                "--cap-drop", "ALL",
                "--security-opt", "no-new-privileges",
                "--pids-limit", "128",
                "--memory", "1g",
                "--cpus", "1",
                "--userns=keep-id",
                "--tmpfs", "/tmp:rw,nosuid,nodev,size=256m",
                "-v", f"{workspace}:/workspace:rw,Z",
                "-w", "/workspace",
                config["image"],
                *execution_command
            ]

            result = subprocess.run(
                container_command,
                capture_output=True,
                text=True,
                timeout=config["timeout"]
            )

            return ExecutionResult(
                success=result.returncode == 0,
                exit_code=result.returncode,
                stdout=result.stdout,
                stderr=result.stderr
            )
        
        except subprocess.TimeoutExpired:
            return ExecutionResult(
                success=False,
                exit_code=None,
                timed_out=True,
                error="Execution timed out"
            )

        except FileNotFoundError as e:
            return ExecutionResult(
                success=False,
                exit_code=None,
                error=str(e)
            )

        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)