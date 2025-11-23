---
name: orchestrate
description: Intelligent task orchestration using specialized model-based agents. Routes tasks based on complexity, executes agents in parallel when beneficial, and uses critique patterns to identify blind spots. Use when you want optimal balance of cost, speed, and quality for complex tasks.
---

# Multi-Agent Orchestrator

This orchestrator intelligently routes tasks to specialized agents based on complexity and requirements.

## When to Use This Skill

Use this skill when:
- Task requires complex planning or reasoning
- You want to optimize for both quality and cost
- Task can benefit from parallel execution
- You need blind spot detection through critique patterns
- You want "ultrathink" mode for maximum quality

## Complexity Levels

**simple**: Single straightforward task → use researcher-sonnet or planner-sonnet directly

**medium**: Standard complexity task → orchestrator selects appropriate agent automatically

**complex**: Multi-faceted problem → may use dual-planning or parallel research

**ultrathink**: Critical decision requiring maximum quality → uses plan-critique-refine pattern with multiple models

## Usage Patterns

### Default Mode (Auto-routing)
The orchestrator analyzes your task and automatically selects the best agent(s).

### Override Mode
You can explicitly request:
- Specific agents: "use planner-opus for this"
- Specific patterns: "use dual-planning" or "apply critique pattern"
- Complexity level: "treat this as ultrathink"

## Agent Capabilities

- **planner-sonnet**: Planning, strategy, task breakdown (most tasks)
- **researcher-sonnet**: Information gathering, analysis, exploration

## Orchestration Patterns

**Single Agent**: Most efficient for straightforward tasks
**Parallel Research**: Multiple research agents work simultaneously
**Dual Planning**: Two planners compare approaches (future)
**Plan-Critique**: Planner → Critic reviews for blind spots (future)
**Ultrathink**: Full multi-model pipeline for maximum quality (future)

## Cost Awareness

The orchestrator estimates API costs before executing expensive patterns and will inform you when a task might incur significant costs.

## Implementation

The orchestrator uses Python scripts in `/scripts` for:
- Task complexity analysis
- Agent routing decisions
- Parallel execution coordination
- Result synthesis

See `/references/routing-rules.md` for detailed routing logic.
