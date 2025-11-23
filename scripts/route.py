#!/usr/bin/env python3
"""
Routing logic for multi-agent orchestrator.

Analyzes task complexity and recommends appropriate agent(s) and execution patterns.
"""

import json
import re
from typing import Dict, List, Tuple
from enum import Enum


class Complexity(Enum):
    """Task complexity levels"""
    SIMPLE = "simple"
    MEDIUM = "medium"
    COMPLEX = "complex"
    ULTRATHINK = "ultrathink"


class Agent(Enum):
    """Available agents"""
    PLANNER_SONNET = "planner-sonnet"
    RESEARCHER_SONNET = "researcher-sonnet"
    # Future agents (Phase 2+)
    PLANNER_OPUS = "planner-opus"
    RESEARCHER_HAIKU = "researcher-haiku"
    CRITIC_OPUS = "critic-opus"


class Pattern(Enum):
    """Execution patterns"""
    SINGLE = "single"
    PARALLEL = "parallel"
    DUAL_PLANNING = "dual-planning"
    PLAN_CRITIQUE = "plan-critique"
    ULTRATHINK = "ultrathink"


# Task complexity indicators (keywords and patterns)
COMPLEXITY_INDICATORS = {
    Complexity.SIMPLE: [
        r"\b(what is|how to|explain|show me|find|search)\b",
        r"\b(quick|simple|basic|straightforward)\b",
    ],
    Complexity.MEDIUM: [
        r"\b(implement|create|build|design|plan)\b",
        r"\b(refactor|optimize|improve|enhance)\b",
        r"\b(analyze|investigate|explore)\b",
    ],
    Complexity.COMPLEX: [
        r"\b(architect|system design|multi-step)\b",
        r"\b(complex|sophisticated|comprehensive)\b",
        r"\b(multiple .*(components|services|systems))\b",
        r"\b(critical|important|strategic)\b",
    ],
    Complexity.ULTRATHINK: [
        r"\b(ultrathink|maximum quality|critical decision)\b",
        r"\b(blind spots?|comprehensive review|thorough analysis)\b",
        r"\b(compare .*approaches?|evaluate .*options?)\b",
    ],
}

# Task type indicators
TASK_TYPE_INDICATORS = {
    "planning": [
        r"\b(plan|strategy|approach|design|architect)\b",
        r"\b(roadmap|steps|breakdown|organize)\b",
        r"\b(how should|what's the best way)\b",
    ],
    "research": [
        r"\b(research|find|search|explore|investigate)\b",
        r"\b(what are|what is|show me|tell me about)\b",
        r"\b(look up|look for|discover)\b",
        r"\b(analyze|examine|review)\b",
    ],
}


def analyze_complexity(task: str, user_hint: str = None) -> Complexity:
    """
    Analyze task complexity based on content and optional user hint.

    Args:
        task: The task description
        user_hint: Optional user-provided complexity hint

    Returns:
        Complexity level
    """
    if user_hint:
        try:
            return Complexity(user_hint.lower())
        except ValueError:
            pass  # Fall through to automatic analysis

    task_lower = task.lower()

    # Check each complexity level
    for complexity, patterns in COMPLEXITY_INDICATORS.items():
        for pattern in patterns:
            if re.search(pattern, task_lower):
                return complexity

    # Default to medium if no clear indicators
    return Complexity.MEDIUM


def determine_task_type(task: str) -> str:
    """
    Determine if task is primarily planning or research.

    Args:
        task: The task description

    Returns:
        "planning" or "research"
    """
    task_lower = task.lower()

    planning_score = 0
    research_score = 0

    # Score based on indicators
    for pattern in TASK_TYPE_INDICATORS["planning"]:
        if re.search(pattern, task_lower):
            planning_score += 1

    for pattern in TASK_TYPE_INDICATORS["research"]:
        if re.search(pattern, task_lower):
            research_score += 1

    # Default to planning if tied
    return "planning" if planning_score >= research_score else "research"


def route_task(
    task: str,
    complexity_hint: str = None,
    user_agent_override: str = None,
    user_pattern_override: str = None
) -> Dict:
    """
    Main routing function. Analyzes task and recommends agent(s) and pattern.

    Args:
        task: The task description
        complexity_hint: Optional user complexity hint (simple/medium/complex/ultrathink)
        user_agent_override: Optional specific agent requested by user
        user_pattern_override: Optional specific pattern requested by user

    Returns:
        Dict with routing decision containing:
            - complexity: Complexity level
            - agents: List of agent(s) to use
            - pattern: Execution pattern
            - rationale: Explanation of routing decision
            - estimated_cost: Relative cost estimate (1x baseline)
    """

    # Analyze complexity
    complexity = analyze_complexity(task, complexity_hint)

    # Determine task type
    task_type = determine_task_type(task)

    # Handle user overrides
    if user_agent_override:
        return {
            "complexity": complexity.value,
            "agents": [user_agent_override],
            "pattern": Pattern.SINGLE.value,
            "rationale": f"User explicitly requested {user_agent_override}",
            "estimated_cost": 1.0,
            "phase": 1
        }

    # Route based on complexity and task type
    if complexity == Complexity.SIMPLE:
        # Simple tasks → single agent, direct execution
        agent = Agent.RESEARCHER_SONNET if task_type == "research" else Agent.PLANNER_SONNET
        return {
            "complexity": complexity.value,
            "agents": [agent.value],
            "pattern": Pattern.SINGLE.value,
            "rationale": f"Simple {task_type} task. Single {agent.value} is most efficient.",
            "estimated_cost": 1.0,
            "phase": 1
        }

    elif complexity == Complexity.MEDIUM:
        # Medium tasks → single agent, may benefit from better model in future
        agent = Agent.PLANNER_SONNET if task_type == "planning" else Agent.RESEARCHER_SONNET
        return {
            "complexity": complexity.value,
            "agents": [agent.value],
            "pattern": Pattern.SINGLE.value,
            "rationale": f"Medium {task_type} task. {agent.value} provides excellent balance of quality and cost.",
            "estimated_cost": 1.0,
            "phase": 1
        }

    elif complexity == Complexity.COMPLEX:
        # Complex tasks → consider parallel or opus (when available)
        if task_type == "research":
            return {
                "complexity": complexity.value,
                "agents": [Agent.RESEARCHER_SONNET.value],
                "pattern": Pattern.SINGLE.value,
                "rationale": "Complex research task. Consider parallel-research pattern in Phase 3 for speed.",
                "estimated_cost": 1.0,
                "phase": 1,
                "future_improvement": "Phase 3 will enable parallel research across multiple areas"
            }
        else:
            return {
                "complexity": complexity.value,
                "agents": [Agent.PLANNER_SONNET.value],
                "pattern": Pattern.SINGLE.value,
                "rationale": "Complex planning task. Consider planner-opus in Phase 2 for maximum reasoning.",
                "estimated_cost": 1.0,
                "phase": 1,
                "future_improvement": "Phase 2 will add planner-opus for complex reasoning"
            }

    else:  # ULTRATHINK
        # Ultrathink → plan-critique pattern (when available)
        return {
            "complexity": complexity.value,
            "agents": [Agent.PLANNER_SONNET.value],
            "pattern": Pattern.SINGLE.value,
            "rationale": "Ultrathink requested. Currently using planner-sonnet. Phase 4 will enable plan-critique with critic-opus.",
            "estimated_cost": 1.0,
            "phase": 1,
            "future_improvement": "Phase 4 will add plan-critique pattern with critic-opus for blind spot detection"
        }


def estimate_cost(agents: List[str], pattern: str) -> float:
    """
    Estimate relative cost compared to baseline (single sonnet = 1.0x).

    Args:
        agents: List of agents to use
        pattern: Execution pattern

    Returns:
        Relative cost multiplier
    """
    # Cost per model (relative to sonnet = 1.0)
    MODEL_COSTS = {
        "haiku": 0.33,
        "sonnet": 1.0,
        "opus": 3.0,
    }

    # Extract model from agent names
    total_cost = 0.0
    for agent in agents:
        if "opus" in agent:
            total_cost += MODEL_COSTS["opus"]
        elif "haiku" in agent:
            total_cost += MODEL_COSTS["haiku"]
        else:
            total_cost += MODEL_COSTS["sonnet"]

    # Pattern overhead
    if pattern == Pattern.DUAL_PLANNING.value:
        total_cost *= 1.2  # Small coordination overhead
    elif pattern == Pattern.PLAN_CRITIQUE.value:
        total_cost *= 1.1
    elif pattern == Pattern.ULTRATHINK.value:
        total_cost *= 1.3

    return total_cost


def format_routing_decision(decision: Dict) -> str:
    """
    Format routing decision for display.

    Args:
        decision: Routing decision dict from route_task()

    Returns:
        Formatted string explaining the routing decision
    """
    output = []
    output.append(f"**Analysis**: {decision['rationale']}")
    output.append(f"**Complexity**: {decision['complexity']}")
    output.append(f"**Agent(s)**: {', '.join(decision['agents'])}")
    output.append(f"**Pattern**: {decision['pattern']}")
    output.append(f"**Estimated Cost**: {decision['estimated_cost']:.1f}x baseline")

    if "future_improvement" in decision:
        output.append(f"\n💡 **Future**: {decision['future_improvement']}")

    return "\n".join(output)


if __name__ == "__main__":
    # Test cases
    test_tasks = [
        ("What is the current implementation of user authentication?", None),
        ("Plan an approach for adding OAuth2 support to the application", None),
        ("Design a comprehensive microservices architecture for the platform", None),
        ("ultrathink: Should we refactor to microservices or keep monolith?", "ultrathink"),
    ]

    print("=== Routing Engine Test Cases ===\n")
    for task, hint in test_tasks:
        print(f"Task: {task}")
        if hint:
            print(f"Hint: {hint}")
        decision = route_task(task, complexity_hint=hint)
        print(format_routing_decision(decision))
        print("-" * 60)
        print()
