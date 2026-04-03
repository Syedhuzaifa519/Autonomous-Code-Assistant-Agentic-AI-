import ast
from pydantic import BaseModel
from typing import List

class CodeValidation(BaseModel):
    valid: bool
    issues: List[str]

def validate_code(code: str, blocked_imports: set[str]) -> CodeValidation:
    issues = []
    
    # 1. Check syntax
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return CodeValidation(valid=False, issues=[f"Syntax error: {e}"])
        
    # 2. Check imports and dangerous calls
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                base_module = alias.name.split('.')[0]
                if base_module in blocked_imports:
                    issues.append(f"Blocked import detected: {base_module}")
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                base_module = node.module.split('.')[0]
                if base_module in blocked_imports:
                    issues.append(f"Blocked import detected: {base_module}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in ("eval", "exec", "compile", "__import__", "open"):
                    issues.append(f"Dangerous function call detected: {node.func.id}")
                    
    return CodeValidation(valid=len(issues) == 0, issues=issues)
