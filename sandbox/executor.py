from models.schemas import ExecutionResult
from .docker_sandbox import DockerSandbox
from .subprocess_sandbox import SubprocessSandbox
from .resource_limits import ResourceLimits

class CodeExecutor:
    def __init__(self, sandbox_type: str = "subprocess"):
        if sandbox_type == "docker":
            self.sandbox = DockerSandbox(ResourceLimits())
        else:
            self.sandbox = SubprocessSandbox(ResourceLimits())

    def execute(self, code: str, test_code: str = "") -> ExecutionResult:
        raw_result = self.sandbox.execute(code, test_code)
        return self._parse_result(raw_result)
        
    def _parse_result(self, raw: ExecutionResult) -> ExecutionResult:
        # Extractor logic for stdout/stderr traceback structured capture
        return raw
