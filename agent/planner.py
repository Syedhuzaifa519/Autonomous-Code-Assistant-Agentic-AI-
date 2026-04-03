import json
from models.schemas import CodingPlan
from agent.llm import get_llm_response

class TaskPlanner:
    def plan(self, task: str) -> CodingPlan:
        prompt = f"""
        You are a senior software engineer planning a solution.
        Do NOT write code yet. Analyze the task and produce a plan.

        Task: {task}

        Respond ONLY in valid JSON matching this schema:
        {{
            "understanding": "Restate the problem",
            "approach": "Algorithm or strategy",
            "edge_cases": ["case1", "case2"],
            "function_signatures": ["def my_func(a: int) -> int:"],
            "test_cases": [
                {{"input_data": "1", "expected_output": "1", "description": "normal case"}}
            ],
            "time_complexity": "O(n)",
            "space_complexity": "O(1)"
        }}
        """
        
        response = get_llm_response(prompt, temperature=0.2)
        try:
            # Simple JSON extraction in case DeepSeek adds markdown fences
            start = response.find("{")
            end = response.rfind("}") + 1
            json_str = response[start:end]
            plan_data = json.loads(json_str)
            return CodingPlan(**plan_data)
        except Exception as e:
            # Fallback simple plan if parsing fails
            print(f"Error parsing plan: {e}")
            return CodingPlan(
                understanding=task,
                approach="Direct implementation",
                edge_cases=[],
                function_signatures=[],
                test_cases=[],
                time_complexity="Unknown",
                space_complexity="Unknown"
            )
