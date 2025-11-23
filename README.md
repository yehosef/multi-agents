# Multi-Agent Orchestrator Plugin

Intelligent multi-agent orchestration for Claude Code that routes tasks to specialized model-based agents for optimal balance of cost, speed, and quality.

## Overview

This plugin provides a hybrid orchestrator system that:
- **Analyzes task complexity** automatically (or accepts user hints)
- **Routes to specialized agents** based on model capabilities (Opus/Sonnet/Haiku)
- **Executes in parallel** when beneficial for speed
- **Uses critique patterns** to identify blind spots and improve quality
- **Optimizes costs** by using the right model for each task

## Current Status: Phase 1 (MVP)

**Available Now**:
- ✅ Orchestrator with intelligent routing
- ✅ planner-sonnet (planning and strategy)
- ✅ researcher-sonnet (research and exploration)
- ✅ Automatic complexity analysis
- ✅ User override support
- ✅ Cost estimation

**Coming Soon**:
- Phase 2: planner-opus, critic-opus, dual-planning, plan-critique patterns
- Phase 3: researcher-haiku, parallel execution, speed optimization
- Phase 4: Full ultrathink mode with 5-step pipeline

## Installation

1. Clone or copy this repository to your Claude Code plugins directory:
```bash
cp -r multi-agents ~/.claude/plugins/multi-agent-orchestrator@local
```

2. Enable the plugin in your Claude Code settings:
```json
{
  "enabledPlugins": {
    "multi-agent-orchestrator@local": true
  }
}
```

3. Restart Claude Code or reload configuration

## Quick Start

### Basic Usage (Auto-routing)

Just describe your task naturally. The orchestrator will analyze complexity and route appropriately:

```
"What is the current authentication implementation?"
→ Routes to researcher-sonnet (simple research)

"Plan an approach for adding OAuth2 support"
→ Routes to planner-sonnet (medium planning)

"Design a comprehensive caching strategy for our microservices"
→ Routes to planner-sonnet (complex planning, notes Phase 2 opus upgrade)
```

### Specify Complexity

You can hint at task complexity:

```
"[simple] Find all uses of UserService"
"[medium] Plan rate limiting implementation"
"[complex] Design system-wide caching strategy"
"[ultrathink] Critical: Should we adopt microservices?"
```

### Override Agent Selection

Request specific agents:

```
"use planner-sonnet to design the API structure"
"have researcher-sonnet investigate performance bottlenecks"
```

### Request Specific Patterns

Ask for specific orchestration patterns:

```
"use dual-planning to compare these two approaches"
"apply critique pattern to review this plan"
"run these research tasks in parallel"
```

Note: Some patterns are Phase 2+ features and will route to best available in Phase 1.

## Architecture

### Agents

**orchestrator** (Sonnet)
- Analyzes incoming tasks
- Determines complexity level
- Routes to appropriate specialized agent(s)
- Coordinates execution and synthesizes results

**planner-sonnet** (Sonnet)
- Strategic planning and task breakdown
- Approach design and architecture
- Trade-off analysis
- Roadmap creation
- Handles 90% of planning tasks efficiently

**researcher-sonnet** (Sonnet)
- Information gathering and exploration
- Codebase investigation
- Pattern analysis
- Comparative research
- Documentation synthesis

### Routing Logic

```python
Simple → Single agent (researcher-sonnet or planner-sonnet)
  Cost: 1.0x | Time: 15-30s

Medium → Single agent (task-type dependent)
  Cost: 1.0x | Time: 30-60s

Complex → Single agent (Phase 1), multi-agent (Phase 2+)
  Cost: 1.0x (Phase 1), 1.5-2.0x (Phase 2+)
  Time: 50-90s (Phase 1)

Ultrathink → Best available (Phase 1), plan-critique (Phase 2+)
  Cost: 1.0x (Phase 1), 10.4x (Phase 4)
  Time: 60-90s (Phase 1), 180-240s (Phase 4)
```

## Examples

### Example 1: Simple Research

**Task**: "Find all API endpoints in this codebase"

**Routing**:
- Complexity: simple
- Agent: researcher-sonnet
- Pattern: single
- Time: ~20s

**Output**: List of endpoints with file:line references

---

### Example 2: Medium Planning

**Task**: "Plan an approach for adding real-time notifications"

**Routing**:
- Complexity: medium
- Agent: planner-sonnet
- Pattern: single
- Time: ~45s

**Output**: Comprehensive plan with objectives, approach, steps, dependencies, risks

---

### Example 3: Complex Architecture (Phase 1)

**Task**: "Design a comprehensive observability strategy for our distributed system"

**Routing**:
- Complexity: complex
- Agent: planner-sonnet (best available in Phase 1)
- Pattern: single
- Time: ~75s
- Note: "Phase 2 will upgrade to planner-opus for deeper reasoning on complex architecture"

**Output**: System design with metrics, logging, tracing strategy. Notes that Phase 2 opus would provide enhanced trade-off analysis.

---

### Example 4: Ultrathink (Phase 1 Baseline)

**Task**: "ultrathink: Should we migrate from PostgreSQL to MongoDB?"

**Routing**:
- Complexity: ultrathink
- Agent: planner-sonnet (Phase 1 best effort)
- Pattern: single
- Time: ~80s
- Note: "Phase 4 will enable full ultrathink pattern with plan-critique-refine"

**Output**: Thorough analysis with recommendation, but notes limitations and suggests waiting for Phase 4 if decision is critical.

---

## Complexity Indicators

### Simple
- Keywords: "what is", "how to", "explain", "find", "search"
- Straightforward information lookup
- Basic code search
- Quick explanations

### Medium
- Keywords: "implement", "create", "plan", "design", "refactor"
- Feature planning
- Code investigation
- Standard refactoring

### Complex
- Keywords: "architect", "system design", "comprehensive", "critical"
- Multi-component systems
- Strategic decisions
- Extensive research

### Ultrathink
- Keywords: "ultrathink", "maximum quality", "critical decision"
- Explicit request for highest quality
- Critical decisions with major consequences
- Blind spot detection needed

## Configuration

Edit `plugin.json` to configure:

```json
{
  "configuration": {
    "defaultComplexity": "auto",           // auto | simple | medium | complex | ultrathink
    "enableCostEstimation": true,         // Show cost estimates
    "allowParallelExecution": true,       // Enable parallel patterns (Phase 3+)
    "maxParallelAgents": 3                // Max concurrent agents
  }
}
```

## Roadmap

### ✅ Phase 1: Foundation (Complete)
- [x] Plugin structure and metadata
- [x] Orchestrator with basic routing
- [x] planner-sonnet agent
- [x] researcher-sonnet agent
- [x] Routing script and logic
- [x] Test cases
- [x] Documentation

### 🚧 Phase 2: Multi-Model Intelligence (Next)
- [ ] planner-opus for complex reasoning
- [ ] critic-opus for blind spot detection
- [ ] Dual-planning pattern
- [ ] Plan-critique pattern
- [ ] Quality comparison testing

### 📅 Phase 3: Parallel Execution
- [ ] researcher-haiku for lightweight tasks
- [ ] Parallel agent executor
- [ ] Result synthesis
- [ ] Speed benchmarking

### 📅 Phase 4: Ultrathink Mode
- [ ] Full 5-step ultrathink pipeline
- [ ] Cost estimation with warnings
- [ ] Performance metrics dashboard
- [ ] Production validation

## Testing

Run routing engine tests:
```bash
cd scripts
python route.py
```

Review test cases:
- `tests/test-simple.md` - Simple task validation
- `tests/test-complex.md` - Medium and complex task validation
- `tests/test-ultrathink.md` - Quality comparison framework

## Cost Estimation

### Model Costs (Relative)
- Haiku: 0.33x baseline
- Sonnet: 1.0x baseline
- Opus: 3.0x baseline

### Pattern Costs (Phase 4)
- Single agent: 1.0x
- Parallel research: ~2.2x
- Dual planning: ~4.2x
- Plan-critique: ~6.6x
- Ultrathink: ~10.4x

**Philosophy**: Use the most cost-effective agent that delivers required quality. Reserve expensive patterns for critical decisions where quality justifies cost.

## When to Use What

### Use Single Agent When:
- Task is straightforward
- Quality requirement is standard
- Speed is important
- Cost optimization matters

### Use Multi-Model When (Phase 2+):
- Decision is critical (major consequences)
- Blind spots could be costly
- Multiple perspectives add value
- Quality > cost tradeoff

### Use Parallel When (Phase 3+):
- Research has independent sub-areas
- Speed matters more than cost
- Tasks can run independently
- Synthesis adds value

### Use Ultrathink When (Phase 4):
- Decision has $100K+ impact
- Strategic direction setting
- Security critical analysis
- Time for deep analysis available

## Contributing

To add new agents:

1. Define agent in `agents/agent-name.md`
2. Update `plugin.json` with agent metadata
3. Add routing logic in `scripts/route.py`
4. Update `references/routing-rules.md`
5. Create test cases
6. Document usage patterns

## License

MIT License - see LICENSE file for details

## Support

- Issues: https://github.com/yourusername/multi-agents/issues
- Discussions: https://github.com/yourusername/multi-agents/discussions

## Research Sources

This plugin's design is informed by:
- [Anthropic's Multi-Agent Research System](https://www.anthropic.com/engineering/multi-agent-research-system) - 90% improvement with orchestration
- [Claude Subagents Guide](https://www.cursor-ide.com/blog/claude-subagents) - Multi-agent patterns
- [LangGraph Plan-and-Execute](https://langchain-ai.github.io/langgraph/tutorials/plan-and-execute/plan-and-execute/) - Planning patterns
- [Agent Orchestration Patterns](https://www.getdynamiq.ai/post/agent-orchestration-patterns-in-multi-agent-systems-linear-and-adaptive-approaches-with-dynamiq) - Orchestration strategies
- [Claude Model Selection](https://stevekinney.com/courses/ai-development/claude-code-model-selection) - Opus/Sonnet/Haiku routing

---

**Status**: Phase 1 MVP Complete | Ready for Testing
**Next**: Phase 2 - Multi-model intelligence with planner-opus and critic-opus
