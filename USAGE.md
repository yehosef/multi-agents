# Usage Guide

Comprehensive guide to using the multi-agent orchestrator plugin.

## Table of Contents

- [Getting Started](#getting-started)
- [Understanding Routing](#understanding-routing)
- [Usage Patterns](#usage-patterns)
- [Advanced Features](#advanced-features)
- [Best Practices](#best-practices)
- [Troubleshooting](#troubleshooting)

## Getting Started

### 1. Basic Task Submission

Simply describe what you want. The orchestrator analyzes your task and routes automatically:

```
"Find all TODO comments in the codebase"
→ researcher-sonnet (simple search)

"Plan how to add user authentication"
→ planner-sonnet (medium planning)
```

### 2. Understanding the Response

The orchestrator will show you its routing decision:

```
**Analysis**: Simple research task requiring code search
**Complexity**: simple
**Agent(s)**: researcher-sonnet
**Pattern**: single
**Estimated Cost**: 1.0x baseline

[Agent output follows...]
```

### 3. Trust the Routing

The orchestrator is designed to make good decisions. Unless you have a specific reason to override, trust its routing.

## Understanding Routing

### How Complexity is Determined

**Automatic Analysis**:
The orchestrator looks for keywords and patterns:

- **Simple**: "what is", "find", "show me", "explain"
- **Medium**: "plan", "design", "implement", "refactor"
- **Complex**: "architect", "comprehensive", "system design", "critical"
- **Ultrathink**: "ultrathink", "maximum quality", "blind spots"

**Manual Hints**:
You can provide complexity hints:

```
"[simple] what does the login function do?"
"[medium] plan the API refactoring"
"[complex] design our microservices architecture"
"[ultrathink] critical: should we rewrite or refactor?"
```

### Task Type Detection

**Planning tasks** → planner-sonnet:
- Contains words like: plan, strategy, approach, design, architect
- Asking "how should" or "what's the best way"
- Requires strategic thinking or breakdown

**Research tasks** → researcher-sonnet:
- Contains words like: find, search, explore, investigate, research
- Asking "what is", "what are", "show me", "tell me about"
- Requires information gathering or analysis

## Usage Patterns

### Pattern 1: Simple Information Lookup

**When**: You need specific information quickly

**Example**:
```
"What authentication method does this app use?"
```

**What Happens**:
1. Routes to researcher-sonnet
2. Searches codebase
3. Returns answer with file:line references
4. Completes in ~20 seconds

**Best For**:
- Quick questions
- Code searches
- Understanding existing implementation
- Finding specific information

---

### Pattern 2: Feature Planning

**When**: You want to plan how to build something

**Example**:
```
"Plan an approach for adding rate limiting to our API"
```

**What Happens**:
1. Routes to planner-sonnet
2. Analyzes requirements
3. Designs approach
4. Provides step-by-step plan
5. Completes in ~45 seconds

**Best For**:
- Feature planning
- Refactoring design
- Implementation strategy
- Task breakdown

---

### Pattern 3: Comprehensive Research

**When**: You need thorough investigation of a topic

**Example**:
```
"Investigate why the dashboard is slow and identify bottlenecks"
```

**What Happens**:
1. Routes to researcher-sonnet
2. Systematic investigation
3. Analyzes multiple potential causes
4. Provides findings with evidence
5. Recommends solutions
6. Completes in ~60 seconds

**Best For**:
- Performance investigation
- Bug hunting
- Pattern analysis
- Understanding complex code

---

### Pattern 4: Complex Architecture Design

**When**: You need sophisticated system design

**Example**:
```
"Design a comprehensive observability strategy for our distributed system"
```

**What Happens** (Phase 1):
1. Routes to planner-sonnet (best available)
2. Provides thorough architectural design
3. Notes: "Phase 2 will enable planner-opus for deeper reasoning"
4. Completes in ~75 seconds

**What Happens** (Phase 2+):
1. Routes to planner-opus
2. Deeper reasoning and trade-off analysis
3. More edge cases considered
4. Higher quality output
5. ~3x cost increase

**Best For**:
- System architecture
- Technology selection
- Strategic planning
- Complex trade-off decisions

---

### Pattern 5: Critical Decisions (Ultrathink)

**When**: Decision has major consequences, need maximum quality

**Example**:
```
"ultrathink: Should we adopt microservices or keep our monolith?"
```

**What Happens** (Phase 1):
1. Routes to planner-sonnet
2. Comprehensive analysis
3. Notes limitations: "Phase 4 will enable full ultrathink pattern"
4. Recommends additional expert review
5. Completes in ~80 seconds

**What Happens** (Phase 4):
1. planner-opus + planner-sonnet plan in parallel
2. critic-opus reviews both for blind spots
3. researcher-sonnet fills in gaps identified
4. Final synthesis with high confidence
5. ~10x cost, ~3x time, much higher quality

**Best For**:
- Strategic direction decisions
- Technology platform selection
- Architecture rewrites
- Security critical changes
- Decisions with $100K+ impact

## Advanced Features

### Override Agent Selection

If you know which agent you want:

```
"use planner-opus to design this system"
"have researcher-sonnet investigate the auth flow"
```

Note: Phase 1 only has planner-sonnet and researcher-sonnet. Requesting unavailable agents will use best available alternative.

### Request Specific Patterns

Ask for specific orchestration patterns:

```
"use dual-planning to compare REST vs GraphQL"
"apply critique pattern to this security plan"
"run these three research tasks in parallel"
```

Note: Advanced patterns are Phase 2+ features. Phase 1 will note the request and use best available approach.

### Complexity Override

Tell the orchestrator how to treat the task:

```
"treat this as simple: what's our current caching strategy?"
"this is complex: design a new auth system"
"ultrathink: critical decision on database migration"
```

Useful when automatic routing doesn't match your needs.

### Cost Awareness

Before expensive operations (Phase 2+), orchestrator will warn:

```
⚠️ Ultrathink pattern estimated at 10.4x baseline cost
This is recommended for critical decisions with major impact.
Continue? [yes/no]
```

You can set cost limits in configuration.

## Best Practices

### 1. Start Simple

Let the orchestrator route automatically first. Only override if you have a specific reason.

**Good**:
```
"Plan how to add OAuth2 support"
→ Trusts automatic routing
```

**Unnecessary**:
```
"use planner-sonnet with single pattern to plan OAuth2"
→ Over-specified for simple request
```

### 2. Be Clear About Criticality

For important decisions, say so:

**Good**:
```
"Critical decision: which database for our new system?"
→ Signals importance, may route to better models
```

**Better**:
```
"ultrathink: Critical decision with $500K migration cost: which database?"
→ Explicitly requests maximum quality
```

### 3. Provide Context

More context = better routing and output:

**Okay**:
```
"Design a caching system"
```

**Better**:
```
"Design a caching system for our e-commerce platform handling 10K req/sec with 50ms p99 latency requirement"
```

### 4. Trust Phase Guidance

If orchestrator says "Phase 2 would improve this", consider whether you can wait or if current quality is sufficient:

**Phase 1 output** (planner-sonnet):
- Solid analysis
- Good for 90% of tasks
- Fast and cost-effective

**Phase 2 output** (planner-opus + critic):
- Deeper analysis
- Catches more blind spots
- Worth it for critical decisions

### 5. Use Right Pattern for Task Type

| Task Type | Best Pattern | Example |
|-----------|-------------|---------|
| Quick lookup | Simple research | "What does this function do?" |
| Feature planning | Medium planning | "Plan user notification system" |
| Investigation | Medium/complex research | "Find performance bottlenecks" |
| Architecture | Complex planning | "Design caching strategy" |
| Critical decision | Ultrathink | "Should we rewrite or refactor?" |

### 6. Understand Cost vs Quality

**Use single agent (1.0x cost) when**:
- Task is routine
- Decision is reversible
- Speed matters
- Quality requirement is standard

**Use expensive patterns (3-10x cost) when**:
- Decision is critical
- Mistakes are costly
- Blind spots could be dangerous
- Quality > cost tradeoff

### 7. Iterate if Needed

If first response isn't sufficient:

```
"That's helpful. Now dive deeper into the security implications"
"Good start. Compare this approach vs using Redis instead"
```

Sometimes two simple tasks are better than one complex task.

## Troubleshooting

### Issue: Routing Seems Wrong

**Symptoms**: Task routed to unexpected agent or complexity

**Solutions**:
1. Provide complexity hint: `[complex] design this system`
2. Override agent: `use planner-sonnet to plan this`
3. Rephrase task to better match intent
4. Check for keywords that might trigger wrong routing

**Example**:
```
"Find the best approach for caching"
→ May route to researcher (contains "find")

Better:
"Design the best approach for caching"
→ Routes to planner (contains "design")
```

### Issue: Output Quality Not Sufficient

**Solutions**:
1. Request higher complexity: `[complex] ...` or `ultrathink: ...`
2. Provide more context about requirements
3. Ask follow-up questions to dive deeper
4. Wait for Phase 2/4 if truly critical decision
5. Combine multiple agents: research first, then plan

**Example**:
```
First: "Research caching options: Redis, Memcached, Varnish"
Then: "Based on that research, plan our caching architecture"
```

### Issue: Taking Too Long

**Solutions**:
1. Break into smaller tasks
2. Request simpler complexity level
3. Use more specific queries
4. Avoid ultrathink for non-critical tasks

### Issue: Costs Too High

**Solutions**:
1. Use automatic routing (optimizes for cost)
2. Avoid ultrathink unless truly needed
3. Break complex tasks into simpler subtasks
4. Configure cost limits in plugin settings
5. Wait for Phase 3 haiku for lightweight tasks

### Issue: Want Parallel Execution

**Status**: Parallel execution is Phase 3 feature

**Workaround**: Run agents sequentially in Phase 1
```
First: "researcher-sonnet: investigate auth options"
Then: "researcher-sonnet: investigate caching options"
```

**Coming in Phase 3**: True parallel execution

## Phase Feature Availability

### ✅ Available Now (Phase 1)

- Automatic routing
- planner-sonnet
- researcher-sonnet
- Single agent pattern
- Complexity hints
- Agent overrides
- Cost estimation

### 🚧 Coming Soon (Phase 2)

- planner-opus (complex reasoning)
- critic-opus (blind spot detection)
- Dual-planning pattern
- Plan-critique pattern
- Quality comparison

### 📅 Future (Phase 3)

- researcher-haiku (fast lightweight tasks)
- True parallel execution
- Speed optimization
- Result synthesis

### 📅 Future (Phase 4)

- Full ultrathink pipeline
- Sophisticated orchestration
- Cost warnings
- Performance dashboard

## Getting Help

**Documentation**:
- README.md - Overview and quick start
- USAGE.md - This guide
- references/routing-rules.md - Detailed routing logic

**Test Cases**:
- tests/test-simple.md - Simple task examples
- tests/test-complex.md - Complex task examples
- tests/test-ultrathink.md - Quality comparison framework

**Support**:
- File issues on GitHub
- Check discussions for Q&A
- Review test cases for examples

## Tips and Tricks

### Tip 1: Use Natural Language

Don't overthink it. Describe what you want naturally:

```
✅ "How should I implement user permissions?"
✅ "Find all the places we call the API"
✅ "Design a scalable notification system"
```

### Tip 2: Experiment with Complexity

Try different complexity levels to see quality differences:

```
"[simple] plan adding user tags"
"[medium] plan adding user tags"
"[complex] plan adding user tags"
```

See which level gives you the output quality you need.

### Tip 3: Chain Tasks

Sometimes better to chain simple tasks than do one complex task:

```
1. "Research current authentication implementation"
2. "Based on that, plan how to add OAuth2"
3. "What are the security considerations?"
```

### Tip 4: Learn from Routing Decisions

Pay attention to how orchestrator routes your tasks. You'll learn what triggers what routing, and can phrase future requests more effectively.

### Tip 5: Save Ultrathink for Real Critical Decisions

Ultrathink is powerful but expensive (10x cost). Use it when:
- Decision has major financial impact
- Mistakes are very costly
- You need maximum confidence
- Time for deeper analysis is available

For routine decisions, trust sonnet-level quality.

---

**Remember**: The orchestrator is designed to make good decisions automatically. Start with natural language requests, let it route, and override only when you have specific needs.
