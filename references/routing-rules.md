# Routing Rules Reference

Detailed routing logic for the multi-agent orchestrator.

## Complexity Analysis

### Simple Tasks
**Indicators**:
- Direct questions (what is, how to, explain)
- Information lookup
- Basic exploration
- Keywords: quick, simple, basic, straightforward

**Routing**: Single agent (researcher-sonnet or planner-sonnet)
**Cost**: 1.0x baseline
**Pattern**: Single execution

**Examples**:
- "What is the current authentication implementation?"
- "Find all uses of the UserService class"
- "Explain how the cache invalidation works"

### Medium Tasks
**Indicators**:
- Implementation requests
- Standard refactoring
- Moderate analysis
- Keywords: implement, create, build, design, plan, refactor, optimize

**Routing**: Single agent (task-type dependent)
**Cost**: 1.0x baseline
**Pattern**: Single execution

**Examples**:
- "Plan an approach for adding rate limiting"
- "Design a new feature for user notifications"
- "Investigate performance bottlenecks in the API"

### Complex Tasks
**Indicators**:
- System design
- Multi-component work
- Strategic decisions
- Keywords: architect, system design, complex, sophisticated, comprehensive, critical

**Routing**:
- Phase 1: Single agent (planner-sonnet or researcher-sonnet)
- Phase 2+: Consider planner-opus or parallel execution
**Cost**: 1.0x baseline (Phase 1), 1.5-2.0x (Phase 2+)
**Pattern**: Single (Phase 1), parallel/dual-planning (Phase 2+)

**Examples**:
- "Design a comprehensive caching strategy across services"
- "Plan migration from REST to GraphQL"
- "Architect a real-time notification system"

### Ultrathink Tasks
**Indicators**:
- Critical decisions
- Explicit ultrathink request
- Blind spot detection needed
- Keywords: ultrathink, maximum quality, critical decision, comprehensive review

**Routing**:
- Phase 1: planner-sonnet (best available)
- Phase 2+: plan-critique pattern (planner-opus → critic-opus)
- Phase 4: Full ultrathink pipeline

**Cost**: 1.0x (Phase 1), 3.5-4.0x (Phase 4)
**Pattern**: Single (Phase 1), plan-critique (Phase 2), ultrathink (Phase 4)

**Examples**:
- "ultrathink: Should we adopt microservices architecture?"
- "Critical decision: Which database should we use for the new system?"
- "Comprehensive analysis: Evaluate our current security posture"

## Task Type Detection

### Planning Tasks
**Indicators**:
- plan, strategy, approach, design, architect
- roadmap, steps, breakdown, organize
- "how should", "what's the best way"

**Agent**: planner-sonnet (or planner-opus for complex)

### Research Tasks
**Indicators**:
- research, find, search, explore, investigate
- "what are", "what is", "show me", "tell me about"
- analyze, examine, review
- look up, look for, discover

**Agent**: researcher-sonnet (or researcher-haiku for simple)

## Agent Selection Matrix

| Complexity | Planning Task | Research Task |
|------------|--------------|---------------|
| Simple | planner-sonnet | researcher-sonnet |
| Medium | planner-sonnet | researcher-sonnet |
| Complex | planner-sonnet (→opus in P2) | researcher-sonnet (→parallel in P3) |
| Ultrathink | planner-sonnet (→opus+critic in P4) | researcher-sonnet (→parallel in P3) |

## Execution Patterns

### Single Agent (Phase 1 - Current)
**When**: All tasks in Phase 1
**Process**: Orchestrator → Single agent → Result
**Cost**: 1.0x baseline
**Speed**: Fastest for simple/medium tasks

### Parallel Research (Phase 3)
**When**: Complex research with independent sub-areas
**Process**: Orchestrator → [Agent A || Agent B] → Synthesis → Result
**Cost**: ~1.8x baseline (2 agents + coordination)
**Speed**: 40-60% faster than sequential
**Example**: Research authentication options across 3 frameworks simultaneously

### Dual Planning (Phase 2)
**When**: Complex planning where multiple perspectives add value
**Process**: Orchestrator → [planner-opus || planner-sonnet] → Compare → Best plan
**Cost**: ~4.0x baseline
**Speed**: Same as single, but higher quality
**Example**: "Compare approach A vs approach B for this architecture"

### Plan-Critique (Phase 2)
**When**: Important decisions, blind spot detection needed
**Process**: Orchestrator → planner-opus → critic-opus (review) → Refined plan
**Cost**: ~4.0x baseline
**Speed**: 2x slower, but catches missed issues
**Example**: "Critique this migration plan and identify risks"

### Ultrathink (Phase 4)
**When**: Critical decisions with major consequences
**Process**:
1. Orchestrator analyzes
2. [planner-opus || planner-sonnet] plan in parallel
3. critic-opus reviews both for gaps
4. researcher-sonnet fills in gaps
5. Final synthesis

**Cost**: ~5.0x baseline
**Speed**: 3x slower, maximum quality
**Example**: "Should we rewrite this system or refactor incrementally?"

## Cost Estimation

### Model Costs (Relative to Sonnet = 1.0x)
- Haiku: 0.33x
- Sonnet: 1.0x
- Opus: 3.0x

### Pattern Overhead
- Single: 0%
- Parallel: +10% (coordination)
- Dual-planning: +20% (comparison)
- Plan-critique: +10% (review)
- Ultrathink: +30% (complex orchestration)

### Example Calculations

**Simple research** (researcher-sonnet, single):
- Cost: 1.0x

**Complex planning** (planner-opus, single) [Phase 2]:
- Cost: 3.0x

**Parallel research** (2x researcher-sonnet, parallel) [Phase 3]:
- Cost: 2.0x × 1.1 = 2.2x

**Plan-critique** (planner-opus + critic-opus) [Phase 2]:
- Cost: (3.0 + 3.0) × 1.1 = 6.6x

**Ultrathink** (opus + sonnet + critic + researcher) [Phase 4]:
- Cost: (3.0 + 1.0 + 3.0 + 1.0) × 1.3 = 10.4x

## User Override Support

### Agent Override
User can request specific agent:
- "use planner-opus for this"
- "have researcher-haiku look this up"

**Handling**: Use requested agent regardless of automatic routing

### Pattern Override
User can request specific pattern:
- "use dual-planning"
- "apply critique pattern"
- "run these in parallel"

**Handling**: Use requested pattern if agents available

### Complexity Override
User can specify complexity:
- "treat this as simple"
- "this is complex"
- "ultrathink mode"

**Handling**: Override automatic complexity analysis

## Phase Availability

### Phase 1 (Current)
- ✅ planner-sonnet
- ✅ researcher-sonnet
- ✅ Single agent pattern
- ✅ Automatic routing
- ✅ User overrides

### Phase 2 (Coming)
- ⏳ planner-opus
- ⏳ critic-opus
- ⏳ Dual planning pattern
- ⏳ Plan-critique pattern

### Phase 3 (Coming)
- ⏳ researcher-haiku
- ⏳ Parallel execution
- ⏳ Result synthesis

### Phase 4 (Coming)
- ⏳ Ultrathink pattern
- ⏳ Full model matrix
- ⏳ Advanced orchestration
- ⏳ Cost optimization
