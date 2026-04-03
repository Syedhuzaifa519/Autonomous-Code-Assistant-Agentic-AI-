import subprocess
import tempfile
import ast
import os
from models.schemas import ExecutionResult
from .resource_limits import ResourceLimits
from .code_validator import validate_code

class SubprocessSandbox:
    def __init__(self, limits: ResourceLimits):
        self.limits = limits

    def execute(self, code: str, test_code: str = "") -> ExecutionResult:
        full_code = f"{code}\n\n{test_code}"
        
        # Pre-execution validation
        validation = validate_code(full_code, self.limits.blocked_imports)
        if not validation.valid:
            return ExecutionResult(
                stdout="",
                stderr="\n".join(validation.issues),
                exit_code=1,
                duration_seconds=0.0,
                error_type="SandboxValidationError"
            )

        with tempfile.TemporaryDirectory() as temp_dir:
            file_path = os.path.join(temp_dir, "solution.py")
            with open(file_path, "w") as f:
                f.write(full_code)

            try:
                result = subprocess.run(
                    ["python", file_path],
                    capture_output=True,
                    text=True,
                    timeout=self.limits.timeout_seconds
                )
                return ExecutionResult(
                    stdout=result.stdout,
                    stderr=result.stderr,
                    exit_code=result.returncode,
                    duration_seconds=0.1  # Simplified
                )
            except subprocess.TimeoutExpired:
                return ExecutionResult(
                    stdout="", stderr="Timeout Executed", exit_code=1,
                    duration_seconds=self.limits.timeout_seconds,
                    timed_out=True
                )
