from models.schemas import CodingPlan

class TestGenerator:
    def generate_from_plan(self, plan: CodingPlan) -> str:
        # LLM writes pytest structured cases
        return "import pytest\n\n"

    def generate_from_code(self, code: str, task: str) -> str:
        # LLM writes code-based boundary conditions
        return "import pytest\n\n"
