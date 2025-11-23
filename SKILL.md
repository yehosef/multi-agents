---
name: orchestrate
description: Experimental multi-agent orchestrator that runs multiple Claude models (Opus/Sonnet/Haiku) in parallel to compare quality and learn which models excel at which tasks. Focused on experimentation and learning, not optimization.
---

# Multi-Agent Orchestrator - Experimental Mode

This skill runs multiple model-based agents in parallel to help you learn which models are best for which tasks.

## Core Concept

Instead of guessing which model (Opus/Sonnet/Haiku) to use, **run multiple in parallel and compare**.

- See quality differences firsthand
- Learn which models excel at which tasks
- Build data-driven intuition about model selection
- Accept slower speed for better learning

## How to Use

### Run Model Comparison

```
"Run all three planning agents in parallel on: [your task]"
```

The orchestrator will execute planner-opus, planner-sonnet, and planner-haiku simultaneously, then present all outputs for comparison.

### Run Plan + Critique

```
"Have planner-sonnet create a plan for [task], then critic-opus review it for blind spots"
```

### Compare Two Models

```
"Run planner-opus and planner-sonnet in parallel on: [complex decision]"
```

### Test Single Model

```
"Use planner-haiku to plan: [simple task]"
```

## Available Agents

**Planning**:
- planner-opus (maximum reasoning, ~3x cost)
- planner-sonnet (balanced, 1x baseline)
- planner-haiku (fast/cheap, ~0.33x cost)

**Research**:
- researcher-opus (deep analysis, ~3x cost)
- researcher-sonnet (balanced, 1x baseline)
- researcher-haiku (fast lookups, ~0.33x cost)

**Critique**:
- critic-opus (find blind spots, ~3x cost)

## What You'll Learn

After running experiments:
- When is Opus worth 3x cost? (specific task characteristics)
- When is Haiku good enough? (where quality reduction doesn't matter)
- Does critique catch real blind spots? (or just noise)
- Best combinations for different task types

## Important Notes

**This is experimentation**: Goal is learning, not production optimization

**Speed trade-off**: Running 3 models in parallel is slower than using 1. That's the point.

**Track results**: Compare outputs and note which models perform better

**Build intuition**: Data-driven understanding beats assumptions

## Experiment Templates

See `/experiments/README.md` for detailed experiment ideas and tracking templates.

**Quick experiments**:
1. Compare all three models on complex planning
2. Test if haiku is sufficient for simple tasks
3. Validate if critic actually catches blind spots
4. Measure if opus 3x cost = 3x quality

## Implementation

Uses Claude Code's Task tool to run multiple agents in parallel (multiple Task calls in single message).

Presents full outputs from all agents plus comparative analysis.

Focus on quality comparison, not speed optimization.
