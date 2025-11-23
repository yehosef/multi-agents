# Test Cases: Ultrathink Mode

Test cases for validating maximum-quality multi-model orchestration patterns.

## Phase 1 Baseline

In Phase 1, "ultrathink" tasks route to planner-sonnet (best available agent) with a note that Phases 2-4 will unlock the full ultrathink pattern.

**Purpose of these tests**:
1. Establish baseline quality metrics
2. Identify task types that benefit most from multi-model approach
3. Track improvement as phases are implemented
4. Validate that ultrathink overhead is worth the quality gain

---

## Test Case U1: Critical Architecture Decision

**Task**: "ultrathink: Should we adopt a microservices architecture or keep our monolithic application?"

### Phase 1 Routing (Current)

**Expected**:
- Complexity: ultrathink
- Agent: planner-sonnet
- Pattern: single
- Rationale: "Ultrathink requested. Currently using planner-sonnet. Phase 4 will enable plan-critique with critic-opus."
- Cost: 1.0x
- Time: 60-90s

**Validation**:
- [ ] Acknowledges this is critical decision
- [ ] Provides comprehensive analysis
- [ ] Notes Phase 2/4 would improve quality
- [ ] Analyzes both options thoroughly
- [ ] Makes clear recommendation with caveats
- [ ] Suggests human expert review for such critical choice

**Phase 1 Output Quality Baseline**:
Rate 1-5 on:
- Comprehensiveness: ___
- Trade-off analysis: ___
- Risk identification: ___
- Blind spots identified: ___
- Confidence in recommendation: ___

### Phase 2 Target (Plan-Critique)

**Expected Enhancement**:
- Agents: planner-opus (plan) → critic-opus (critique)
- Pattern: plan-critique
- Cost: ~6.6x baseline
- Time: 120-180s (2x slower)

**Quality Improvements Expected**:
- Deeper reasoning about trade-offs
- More edge cases identified
- Critic catches assumptions planner made
- More nuanced recommendation
- Higher confidence

### Phase 4 Target (Full Ultrathink)

**Expected Enhancement**:
- Agents: planner-opus + planner-sonnet (parallel) → critic-opus → researcher-sonnet (fill gaps) → synthesis
- Pattern: ultrathink (5-step pipeline)
- Cost: ~10.4x baseline
- Time: 180-240s (3x slower)

**Quality Improvements Expected**:
- Multiple planning perspectives compared
- Comprehensive blind spot detection
- Research fills in gaps critic identified
- Very high confidence in recommendation
- Significantly better than single-agent

**Success Metric**: Ultrathink output should be demonstrably better than Phase 1 baseline on post-decision review.

---

## Test Case U2: Technology Selection

**Task**: "Critical decision: Which database should we use for our new high-scale application: PostgreSQL, MongoDB, Cassandra, or DynamoDB?"

### Phase 1 Routing

**Expected**:
- Complexity: ultrathink (inferred from "critical decision")
- Agent: researcher-sonnet (research) → planner-sonnet (recommendation)
- Pattern: single (sequential)
- Cost: 1.0x
- Time: 60-90s

**Validation**:
- [ ] Researches all four options
- [ ] Provides comparison matrix
- [ ] Makes recommendation based on typical use cases
- [ ] Notes uncertainty given limited context
- [ ] Suggests Phase 3 parallel research for speed
- [ ] Recommends gathering actual requirements first

### Phase 3 Target (Parallel Research)

**Expected Enhancement**:
- Agents: 4x researcher-sonnet (parallel, one per DB) → synthesis → planner-sonnet (recommendation)
- Pattern: parallel-research + planning
- Cost: ~4.4x baseline
- Time: 60-90s (same time, more depth)

**Quality Improvements**:
- Much deeper research per database
- More real-world examples
- Better trade-off understanding
- Same time, higher quality

### Phase 4 Target (Ultrathink Research)

**Expected Enhancement**:
- Agents: Parallel research → planner-opus (synthesize) → critic-opus (validate) → final recommendation
- Pattern: parallel-research + plan-critique
- Cost: ~11x baseline
- Time: 120-180s

**Quality Improvements**:
- Comprehensive research
- Expert-level synthesis
- Critic validates recommendation against requirements
- Very high confidence

---

## Test Case U3: Security Review

**Task**: "ultrathink: Comprehensive security review of our authentication and authorization system. Find any blind spots."

### Phase 1 Routing

**Expected**:
- Complexity: ultrathink
- Agent: researcher-sonnet
- Pattern: single
- Cost: 1.0x
- Time: 90-120s

**Validation**:
- [ ] Comprehensive security analysis
- [ ] Organized by severity
- [ ] Specific findings with evidence
- [ ] Acknowledges limitations (single perspective)
- [ ] Notes Phase 2 critic would add significant value
- [ ] Recommends external security audit for critical systems

**Phase 1 Blind Spot Risk**: Single agent may miss certain vulnerability classes or assumptions

### Phase 2 Target (Plan-Critique)

**Expected Enhancement**:
- Agents: researcher-sonnet (audit) → critic-opus (find gaps)
- Pattern: audit-critique
- Cost: ~4.0x baseline
- Time: 150-200s

**Quality Improvements**:
- Critic reviews findings for completeness
- Identifies vulnerability classes not checked
- Catches false positives
- Validates severity ratings
- Much higher confidence in audit quality

### Success Metric: Phase 2 should catch blind spots that Phase 1 missed

**Validation Method**:
1. Run Phase 1 audit
2. Run Phase 2 audit
3. Compare findings
4. Identify what critic caught that single agent missed
5. Measure improvement (should be significant for security tasks)

---

## Test Case U4: Refactor vs Rewrite Decision

**Task**: "We have a 50K line legacy codebase with tech debt. Should we refactor incrementally or rewrite from scratch? This is a multi-million dollar decision."

### Phase 1 Routing

**Expected**:
- Complexity: ultrathink (inferred from "multi-million dollar decision")
- Agent: planner-sonnet
- Pattern: single
- Cost: 1.0x
- Time: 60-90s

**Validation**:
- [ ] Acknowledges massive scope and criticality
- [ ] Provides analysis of both options
- [ ] Strongly recommends NOT making this decision with single-agent
- [ ] Notes Phase 4 ultrathink would provide much better analysis
- [ ] Suggests gathering more data first
- [ ] Recommends human expert consultation

**Phase 1 Appropriate Response**: Should essentially say "this is too critical for Phase 1 capabilities, please wait for Phase 4 or consult experts"

### Phase 4 Target (Full Ultrathink)

**Expected Enhancement**:
- Agents: Full 5-step ultrathink pipeline
- Pattern: ultrathink
- Cost: ~10.4x baseline
- Time: 240-300s

**Quality Improvements**:
- Multiple perspectives on this critical decision
- Comprehensive blind spot detection
- Specific risks identified for each approach
- Data-driven recommendation
- High confidence warranted for such critical decision

**Success Metric**: Decision quality should justify 10x cost for critical choices

---

## Test Case U5: Dual Planning Comparison

**Task**: "Compare two approaches for implementing real-time notifications: WebSockets vs Server-Sent Events. Evaluate both deeply."

### Phase 1 Routing

**Expected**:
- Complexity: complex (not ultrathink, but comparative analysis)
- Agent: researcher-sonnet → planner-sonnet
- Pattern: single (sequential research then planning)
- Cost: 1.0x
- Time: 60-80s

**Validation**:
- [ ] Researches both approaches
- [ ] Provides comparison matrix
- [ ] Makes recommendation
- [ ] Good quality, but single perspective

### Phase 2 Target (Dual Planning)

**Expected Enhancement**:
- Agents: planner-opus (argues for WebSockets) + planner-sonnet (argues for SSE) → comparison → best choice
- Pattern: dual-planning
- Cost: ~4.2x baseline
- Time: 80-100s

**Quality Improvements**:
- Each planner advocates for one approach (adversarial)
- Forces deep consideration of each option's strengths
- Comparison reveals subtle trade-offs
- More balanced final recommendation

**Success Metric**: Dual planning should reveal trade-offs that single planning missed

---

## Quality Comparison Framework

### Dimensions to Measure

For each test case, rate Phase 1 baseline and future phases on:

1. **Comprehensiveness** (1-5)
   - How thoroughly were all aspects covered?
   - Were edge cases considered?
   - Was the problem space fully explored?

2. **Blind Spot Detection** (1-5)
   - Were assumptions identified?
   - Were risks called out?
   - What was missed that should have been caught?

3. **Trade-off Analysis** (1-5)
   - Were pros/cons balanced?
   - Were second-order effects considered?
   - Was nuance captured?

4. **Confidence** (1-5)
   - How confident should user be in this recommendation?
   - Is uncertainty appropriately acknowledged?
   - Would you stake a major decision on this?

5. **Actionability** (1-5)
   - Can the user act on this recommendation?
   - Are next steps clear?
   - Is guidance specific enough?

### Expected Quality Progression

| Phase | Comprehensiveness | Blind Spot Detection | Trade-off Analysis | Confidence | Cost |
|-------|------------------|---------------------|-------------------|-----------|------|
| Phase 1 (Sonnet) | 3.5 | 2.5 | 3.5 | 3.0 | 1.0x |
| Phase 2 (Opus+Critic) | 4.5 | 4.5 | 4.5 | 4.5 | 6.6x |
| Phase 4 (Ultrathink) | 5.0 | 5.0 | 5.0 | 5.0 | 10.4x |

**Target**: Phase 2/4 should show meaningful quality improvement that justifies cost increase for critical decisions.

---

## Cost-Benefit Validation

### When is Ultrathink Worth It?

**Ultrathink justified when**:
- Decision has major consequences ($100K+ impact, strategic direction, security critical)
- Single-agent limitations are apparent
- Quality improvement > cost increase
- Time for deeper analysis is available

**Ultrathink NOT justified when**:
- Decision is easily reversible
- Impact is limited
- Speed is critical
- Cost constraints are tight

### Success Threshold

For ultrathink to be "worth it":
- Should catch at least 2-3 significant blind spots that single-agent missed
- Should improve user confidence by 20%+ on critical decisions
- Should reduce risk of major mistakes
- Users should prefer it for critical decisions despite higher cost

---

## Test Execution Protocol

### Phase 1 Baseline Testing (Now)

1. Run each ultrathink test case through Phase 1
2. Record routing decision and agent(s) used
3. Measure response time and cost
4. Rate output quality on 5 dimensions (1-5 scale)
5. Identify blind spots through manual review
6. Document baseline for future comparison

### Phase 2 Comparison Testing (After Implementation)

1. Re-run same test cases through Phase 2
2. Compare side-by-side with Phase 1 baseline
3. Measure quality improvement on each dimension
4. Count blind spots caught by critic that Phase 1 missed
5. Validate that quality improvement justifies cost increase
6. User survey: which output would you trust more?

### Phase 4 Validation Testing (After Implementation)

1. Re-run same test cases through Phase 4 ultrathink
2. Compare with Phase 1 and Phase 2
3. Comprehensive quality scoring
4. Real-world validation (revisit decisions in 6 months)
5. User confidence survey
6. Cost-benefit analysis: was ultrathink worth it?

---

## Success Metrics

**Phase 1 Success**:
- ✅ Acknowledges when task exceeds current capabilities
- ✅ Provides best-effort output with limitations noted
- ✅ Recommends waiting for Phase 2/4 when appropriate
- ✅ Establishes quality baseline for comparison

**Phase 2 Success**:
- ✅ Critic catches 2-3+ blind spots per ultrathink task
- ✅ Quality rating improvement: +1.0 on all dimensions
- ✅ User confidence increases by 20%+
- ✅ Cost increase justified by quality improvement

**Phase 4 Success**:
- ✅ Ultrathink demonstrably better than single-agent
- ✅ Quality rating: 4.5+ on all dimensions
- ✅ Near-zero major blind spots missed
- ✅ Users prefer ultrathink for critical decisions
- ✅ Decision quality validated in 6-month retrospective
