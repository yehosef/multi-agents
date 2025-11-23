# Experiment Templates

Templates for running multi-model experiments to learn which agents excel at which tasks.

## Quick Experiments

### Experiment 1: Planning - All Three Models

**Task**: "Design an approach for adding real-time notifications to a web application"

**Method**: Run all three planning agents in parallel

**Request**:
```
Run all three planning agents in parallel on this task:
"Design an approach for adding real-time notifications to a web application"

Compare their outputs to see which provides the best quality.
```

**What to Evaluate**:
- Depth of analysis
- Practical actionability
- Edge cases identified
- Trade-off analysis
- Overall quality vs cost

---

### Experiment 2: Research - Model Comparison

**Task**: "Investigate authentication options for a new application"

**Method**: Run all three research agents in parallel

**Request**:
```
Run all three research agents (opus/sonnet/haiku) in parallel on:
"Research authentication approaches: JWT, OAuth2, and session-based. Compare their trade-offs."

I want to see the quality differences between models.
```

**What to Evaluate**:
- Depth vs breadth
- Insight quality
- Speed differences
- Whether opus depth is worth 3x cost

---

### Experiment 3: Plan + Critique

**Task**: "Plan a database migration strategy"

**Method**: Sonnet plans, Opus critiques

**Request**:
```
First: Have planner-sonnet create a plan for migrating our database from PostgreSQL to MongoDB
Second: Have critic-opus review that plan for blind spots

I want to see if the critic actually catches important issues.
```

**What to Evaluate**:
- Does critic find real blind spots?
- Are the issues meaningful?
- Is the critique worth the extra cost?

---

### Experiment 4: Opus vs Sonnet Head-to-Head

**Task**: Complex architectural decision

**Method**: Direct comparison on critical decision

**Request**:
```
Run both planner-opus and planner-sonnet in parallel on:
"Should we adopt a microservices architecture or keep our monolith?"

This is a critical decision - I want to see if opus provides meaningfully better analysis.
```

**What to Evaluate**:
- Does opus identify risks sonnet misses?
- Is the reasoning deeper?
- Is it worth 3x cost for critical decisions?

---

### Experiment 5: Haiku Viability Test

**Task**: Simple planning

**Method**: Test if haiku is good enough for simple tasks

**Request**:
```
Use planner-haiku to plan:
"Add email validation to user registration form"

I want to see if haiku can handle simple tasks adequately.
```

**What to Evaluate**:
- Is output complete?
- Any critical steps missed?
- Is 3x cost savings worth any quality reduction?

---

## Systematic Experiment Series

### Series A: Planning Quality Ladder

Test same task through all three models:

1. Simple task (expect haiku to be fine)
2. Medium task (expect sonnet to shine)
3. Complex task (test if opus adds value)
4. Critical task (see if opus is necessary)

**Track**: At what complexity level does each model start to struggle?

---

### Series B: Research Depth Analysis

Test research tasks requiring different depths:

1. Quick lookup (haiku should excel)
2. Moderate investigation (sonnet territory)
3. Deep analysis (opus advantage?)
4. Pattern synthesis (opus should win)

**Track**: Where is the quality inflection point?

---

### Series C: Critique Value Validation

Test critique pattern on various plan qualities:

1. Good plan (does critic find anything?)
2. Flawed plan (does critic catch flaws?)
3. Blind-spot heavy plan (acid test for critic)

**Track**: When does critique add real value?

---

### Series D: Cost-Benefit Analysis

Same task, increasing model cost:

1. haiku only (baseline: 0.33x cost)
2. sonnet only (baseline: 1x cost)
3. opus only (baseline: 3x cost)
4. sonnet + opus critique (4x cost)
5. all three parallel + compare (4.33x cost)

**Track**: Marginal quality gain per cost increase

---

## Data to Collect

For each experiment, record:

### Objective Metrics
- Task completion (yes/no)
- Time taken
- Actual cost (model usage)
- Output length
- Specific elements included (e.g., edge cases identified)

### Subjective Quality (1-5 scale)
- Completeness
- Depth of analysis
- Insight quality
- Actionability
- Overall usefulness

### Comparative Analysis
- What did higher model catch that lower missed?
- Where did lower model provide same quality?
- Critical differences vs trivial differences
- Would you rely on this for real work?

### Learning
- When to use which model
- Which tasks justify higher cost
- Where cheaper models are sufficient
- Patterns in model strengths/weaknesses

---

## Experiment Log Template

```markdown
# Experiment Log: [Date]

## Experiment: [Name]

**Task**: [Exact task given to agents]

**Agents Run**: [opus/sonnet/haiku - which ones]

**Pattern**: [single/parallel/critique/etc.]

### Results

#### [Agent 1] Output
[Full output]

Quality (1-5): ___
Notes: ___

#### [Agent 2] Output
[Full output]

Quality (1-5): ___
Notes: ___

### Comparison

**What higher model caught that lower missed**:
- [Item 1]
- [Item 2]

**Where models were equivalent**:
- [Item 1]

**Cost vs Quality**:
- Actual cost: [X]x baseline
- Quality improvement: [describe]
- Worth it? [yes/no/depends]

### Learning

**For this task type** ([planning/research/etc.]):
- Best model: [model] because [reason]
- Sufficient model: [model] (good enough)
- Overkill: [model] (unnecessary cost)

**General insight**:
[What did you learn about when to use which model?]

### Next Experiment

Based on this, next test:
[What to try next]
```

---

## How to Use These Templates

1. **Pick an experiment** from above
2. **Run it** by asking the orchestrator
3. **Evaluate results** using the criteria
4. **Log findings** using the template
5. **Iterate** based on what you learn

## Goal

Build intuition and data about:
- When opus is worth 3x cost
- When sonnet is the sweet spot
- When haiku is good enough
- Whether critique adds value
- Best patterns for different task types

This is learning through experimentation, not premature optimization.
