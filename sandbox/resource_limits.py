from pydantic import BaseModel
from typing import Optional, Set

class ResourceLimits(BaseModel):
    """Hard limits for code execution. Non-negotiable."""
    timeout_seconds: int = 30
    max_memory_mb: int = 256
    max_cpu_seconds: int = 10
    max_output_bytes: int = 1_000_000
    max_file_size_bytes: int = 10_000_000
    allow_network: bool = False
    allow_filesystem_write: bool = False
    allowed_imports: Optional[Set[str]] = None
    blocked_imports: Set[str] = {
        "os", "subprocess", "shutil", "pathlib",
        "socket", "http", "urllib", "requests",
        "ctypes", "importlib",
        "signal", "resource",
    }
