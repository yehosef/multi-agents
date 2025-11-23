# Multi-Agent Orchestrator - Experimental

**Experimental multi-agent system that runs multiple Claude models (Opus/Sonnet/Haiku) in parallel to compare quality and learn which models excel at which tasks.**

## Purpose

This is an **experiment**, not an optimization. The goal is to:
- Run same tasks through multiple models simultaneously
- Compare outputs to see quality differences
- Learn which models are best for which task types
- Build intuition about when to use Opus vs Sonnet vs Haiku

**Trade-off**: Speed will be worse (running multiple models), but quality insights are the goal.

## Quick Start

### 1. Install

Copy this directory to your Claude Code plugins:
```bash
cp -r multi-agents ~/.claude/plugins/multi-agent-orchestrator@local
```

Enable in Claude Code settings.

### 2. Run Your First Experiment

Try this:
```
Run all three planning agents in parallel on: "Design an approach for adding user authentication"

I want to compare opus vs sonnet vs haiku quality.
```

The orchestrator will execute all three models simultaneously and show you the outputs side-by-side for comparison.

### 3. Compare Results

You'll see:
- Full output from each model
- Quality comparison
- What each model caught or missed
- Learning about when each model is worth it

## Available Agents

### Planning Agents (by model)
- **planner-opus**: Maximum reasoning, complex trade-offs (~3x cost)
- **planner-sonnet**: Balanced quality and cost (baseline 1x)
- **planner-haiku**: Fast, simple planning (~0.33x cost)

### Research Agents (by model)
- **researcher-opus**: Deep investigation, sophisticated analysis (~3x cost)
- **researcher-sonnet**: Balanced research quality (baseline 1x)
- **researcher-haiku**: Fast lookups, simple gathering (~0.33x cost)

### Special Agents
- **critic-opus**: Finds blind spots and improves quality through critique (~3x cost)

## Experimental Patterns

### Pattern 1: Model Comparison
Run same task through all three models, compare quality

```
"Run all three planning agents on: [your task]"
```

### Pattern 2: Plan + Critique
Planner creates plan, critic finds blind spots

```
"Have planner-sonnet create a plan, then critic-opus review it"
```

### Pattern 3: Opus vs Sonnet Head-to-Head
Compare top two models directly

```
"Run planner-opus and planner-sonnet in parallel on: [complex decision]"
```

### Pattern 4: Haiku Viability Test
Test if cheapest model is good enough

```
"Use planner-haiku to plan: [simple task]"
```

## Example Experiments

See `experiments/README.md` for detailed experiment templates.

**Quick experiments to try**:

1. **Planning comparison**: "Run all three planning agents on: Design a caching strategy"
2. **Research comparison**: "Run all research agents on: Investigate performance bottlenecks"
3. **Critique test**: "Have sonnet plan database migration, then opus critic review"
4. **Cost-benefit**: "Is opus 3x better than sonnet on this architecture decision?"

## What to Learn

### Key Questions

1. **When is Opus worth 3x cost?**
   - What task types benefit from maximum reasoning?
   - Does it catch things Sonnet misses?
   - Is the quality difference meaningful?

2. **When is Haiku good enough?**
   - What tasks are simple enough for cheapest model?
   - Is 3x cost savings worth any quality reduction?
   - Where does it fall short?

3. **Does critique add value?**
   - Do critics catch real blind spots?
   - Is the extra review step worth it?
   - When is it most valuable?

4. **Best combinations?**
   - Sonnet plan + Opus critique?
   - Just use Opus directly?
   - All three models then compare?

### Data to Track

For each experiment, note:
- Which model produced best output (subjective)
- What higher models caught that lower missed (specific)
- Whether quality difference justified cost difference
- Recommendation for similar future tasks

## How Parallel Execution Works

The orchestrator uses Claude Code's Task tool to run multiple agents simultaneously:

```
Single message with multiple Task tool calls:
- Task 1: Run planner-opus
- Task 2: Run planner-sonnet
- Task 3: Run planner-haiku

All execute in parallel, then orchestrator presents comparison.
```

**Note**: This means speed is 3x SLOWER than using one model (running 3 in parallel still takes time). But you get 3 outputs to compare, which is the point.

## Repository Structure

```
multi-agents/
├── agents/                   # All 8 agents
│   ├── orchestrator.md      # Experimental coordinator
│   ├── planner-opus.md      # Opus planning
│   ├── planner-sonnet.md    # Sonnet planning
│   ├── planner-haiku.md     # Haiku planning
│   ├── researcher-opus.md   # Opus research
│   ├── researcher-sonnet.md # Sonnet research
│   ├── researcher-haiku.md  # Haiku research
│   └── critic-opus.md       # Opus critique
├── experiments/             # Experiment templates
│   └── README.md           # How to run experiments
├── README.md               # This file
└── plugin.json             # Plugin configuration
```

## Honest Assessment

**This is an experiment**. You're trading speed for learning.

**It will work well if**:
- You actually run experiments and compare outputs
- You track which models perform better for which tasks
- You build intuition from data, not assumptions
- You're willing to pay 3-4x costs temporarily to learn

**It will fail if**:
- You don't actually compare the outputs
- You assume Opus is always better without testing
- You don't track learnings systematically
- Speed matters more than quality insights

**The real test**: After running experiments, do you have clear intuition about when to use which model? If yes, experiment succeeded. If no, you're just burning API credits.

## Next Steps

1. **Run experiments** - Use templates in `experiments/README.md`
2. **Track learnings** - Note which models excel at what
3. **Build intuition** - Develop sense for when to use each model
4. **Optimize later** - Once you know what works, optimize routing

## Philosophy

**Experiment first, optimize later.**

Don't guess which model is best for which task. Run them in parallel, compare outputs, and let data inform your decisions.

Speed will be worse short-term, but you'll learn which models actually deliver value for which tasks. That's worth more than premature optimization.

## License

MIT License - Experiment freely

## Contributing

Found interesting patterns about which models excel at what? Share your experiment results!

---

**Status**: Experimental - Ready for Testing
**Goal**: Learn which models are best for which tasks through parallel comparison
