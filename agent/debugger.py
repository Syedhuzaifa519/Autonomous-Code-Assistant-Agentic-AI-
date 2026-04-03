import json
from models.schemas import ErrorAnalysis, ExecutionResult, TestResults
from agent.llm import get_llm_response

class ErrorAnalyzer:
    def analyze(self, code: str, result: ExecutionResult, test_results: TestResults | None = None) -> ErrorAnalysis:
        prompt = f"""
        Analyze this error and identify the root cause in JSON format.
        CODE: {code}
        ERROR MSG: {result.stderr or result.stdout}
        
        Respond ONLY in JSON matching this schema:
        {{
            "error_category": "runtime",
            "root_cause": "Explanation",
            "problematic_code": "Line of code",
            "suggested_fix": "Fix explanation",
            "confidence": "high",
            "should_rewrite": false
        }}
        """
        response = get_llm_response(prompt, temperature=0.1)
        try:
            start = response.find("{")
            end = response.rfind("}") + 1
            data = json.loads(response[start:end])
            return ErrorAnalysis(**data)
        except Exception as e:
            return ErrorAnalysis(
                error_category="logic",
                root_cause=f"Parse Error: {str(e)}",
                problematic_code="...",
                suggested_fix="Try rewriting the function safely.",
                confidence="low"
            )
