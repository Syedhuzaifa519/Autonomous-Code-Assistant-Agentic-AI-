from pydantic import BaseModel
from typing import Literal, List, Dict, Optional
from datetime import datetime

class TestCase(BaseModel):
    input_data: str
    expected_output: str
    description: str

class CodingPlan(BaseModel):
    understanding: str
    approach: str
    edge_cases: List[str]
    function_signatures: List[str]
    test_cases: List[TestCase]
    time_complexity: str
    space_complexity: str

class GeneratedCode(BaseModel):
    code: str
    language: str = "python"
    has_main_block: bool
    imports: List[str]
    functions: List[str]
    line_count: int
    is_valid_syntax: bool
    syntax_error: Optional[str] = None

class TestFailure(BaseModel):
    test_name: str
    failure_type: str
    message: str
    expected: Optional[str]
    actual: Optional[str]

class TestResults(BaseModel):
    total_tests: int
    passed: int
    failed: int
    errors: int
    failure_details: List[TestFailure]
    all_passed: bool

    @property
    def pass_rate(self) -> float:
        return self.passed / max(self.total_tests, 1)

class Reflection(BaseModel):
    scores: Dict[str, int]
    overall_score: float
    verdict: Literal["accept", "revise"]
    issues: List[str]
    suggestions: List[str]

class ExecutionResult(BaseModel):
    stdout: str
    stderr: str
    exit_code: int
    duration_seconds: float
    timed_out: bool = False
    memory_exceeded: bool = False
    error_type: Optional[str] = None
    error_message: Optional[str] = None
    error_line: Optional[int] = None
    traceback: Optional[str] = None

    @property
    def success(self) -> bool:
        return self.exit_code == 0 and not self.timed_out and not self.memory_exceeded

    @property
    def has_error(self) -> bool:
        return not self.success

class ErrorAnalysis(BaseModel):
    error_category: Literal["syntax", "runtime", "logic", "timeout", "import", "test_failure"]
    root_cause: str
    problematic_code: str
    suggested_fix: str
    confidence: Literal["high", "medium", "low"]
    should_rewrite: bool = False

class TokenUsage(BaseModel):
    prompt_tokens: int
    completion_tokens: int
    total: int
    cost: float

class IterationRecord(BaseModel):
    iteration: int
    action: Literal["plan", "generate", "execute", "diagnose", "fix", "test", "reflect"]
    code_snapshot: Optional[str] = None
    execution_result: Optional[ExecutionResult] = None
    error_analysis: Optional[ErrorAnalysis] = None
    test_results: Optional[TestResults] = None
    duration_seconds: float
    token_usage: TokenUsage
    timestamp: datetime

class Solution(BaseModel):
    task: str
    plan: CodingPlan
    final_code: str
    test_code: str
    test_results: Optional[TestResults]
    reflection: Optional[Reflection]
    iterations: List[IterationRecord]
    total_attempts: int
    success: bool
    total_tokens: int
    total_cost: float
    total_duration: float
