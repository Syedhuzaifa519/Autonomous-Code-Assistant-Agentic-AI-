from models.schemas import CodingPlan, GeneratedCode, ErrorAnalysis
from agent.llm import get_llm_response
import ast

def _extract_code(response: str) -> str:
    if "```python" in response:
        return response.split("```python")[1].split("```")[0].strip()
    elif "```" in response:
        return response.split("```")[1].split("```")[0].strip()
    return response.strip()

class CodeGenerator:
    def generate(self, task: str, plan: CodingPlan) -> GeneratedCode:
        prompt = f"""
        You are an expert Python developer. Write clean, well-structured code.

        TASK: {task}
        APPROACH: {plan.approach}
        EDGE CASES: {plan.edge_cases}

        Return ONLY the Python code. No markdown, no explanation.
        """
        response = get_llm_response(prompt, temperature=0.3)
        code_str = _extract_code(response)
        
        is_valid = True
        try:
            ast.parse(code_str)
        except SyntaxError:
            is_valid = False
            
        return GeneratedCode(
            code=code_str,
            has_main_block="__main__" in code_str,
            imports=[],
            functions=[],
            line_count=len(code_str.splitlines()),
            is_valid_syntax=is_valid
        )

    def generate_fix(self, original_code: str, error: ErrorAnalysis, attempt: int) -> GeneratedCode:
        prompt = f"""
        The following code has an error. Fix ONLY the error. Do not rewrite everything.

        CODE:
        {original_code}

        ERROR TYPE: {error.error_category}
        ROOT CAUSE: {error.root_cause}
        SUGGESTED FIX: {error.suggested_fix}

        Return ONLY the COMPLETE fixed Python code.
        """
        response = get_llm_response(prompt, temperature=0.1)
        code_str = _extract_code(response)
        
        return GeneratedCode(
            code=code_str,
            has_main_block="__main__" in code_str,
            imports=[],
            functions=[],
            line_count=len(code_str.splitlines()),
            is_valid_syntax=True
        )
