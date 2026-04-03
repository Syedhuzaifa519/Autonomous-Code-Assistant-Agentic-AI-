# Autonomous Code Assistant Agent

An Autonomous Code Assistant Agent built with a self-correcting loop pattern. This agent accepts coding tasks in natural language, plans an approach, generates Python code, safely executes it in a sandbox, diagnoses any errors, and implements targeted fixes iteratively until success.

## Core Features

- **Self-Correcting Loop**: A resilient agent loop that handles failures gracefully by parsing tracebacks, diagnosing issues, and applying targeted code fixes.
- **Sandboxed Execution**: Evaluates untrusted AI-generated code securely. Uses Docker for hard isolation, with a fallback to subprocesses.
- **Enforced Safety Bounds**: Strictly bound execution limits including memory ceilings, CPU usage, disabled network access, and execution timeouts.
- **Extensive Testing Mode**: Automatically writes tests based on its own planning phase and evaluates candidate implementations against these edge cases.
- **Self-Reflection**: Reviews successful solutions to suggest refactoring, style, and complexity improvements.
- **Benchmarking Suite**: Run comparative trials across difficulty scales to observe agent effectiveness under variable iteration budgets.

## Technology Stack

- **Python 3.12+**
- **Docker SDK** for sandbox orchestration
- **DeepSeek API** (via OpenAI SDK) for agent logic
- **Pydantic** for structured parsing
- **pytest** for agent test extraction
- **pytest-style assertions** dynamically generated

## Quickstart Setup

1. **Clone and Setup**
   ```bash
   git clone <your-repo>
   cd code-assistant-agent
   pip install -r requirements.txt
   ```

2. **Configure Environment**
   Open `.env.example`, copy it to `.env` and assign your API keys.
   ```bash
   cp .env.example .env
   ```

3. **Build Sandbox Container**
   You require Docker active to build the runtime container.
   ```bash
   docker build -t python-sandbox -f Dockerfile.sandbox .
   ```

4. **Run Agent**
   ```bash
   python main.py solve "Write a function that finds all anagrams of a word in a list of words"
   ```

## Architecture

The system is broken down into structured components to enforce safe and progressive reasoning:
- `agent/`: Brain of the agent including the planner, generator, debugger, reflector, and core loop.
- `sandbox/`: Security boundary for code execution using Docker or subprocess isolation.
- `testing/`: Generates and validates self-written unit tests.
- `models/`: Centralized Pydantic schemas.
- `benchmarks/`: Systematic tasks to evaluate agent success vs attempts.

---
*Built as a showcase for the power of the Self-Correcting Execution Pattern.*
