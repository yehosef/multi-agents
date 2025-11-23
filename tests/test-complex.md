# Test Cases: Medium & Complex Complexity

Test cases for validating medium and complex task routing and execution.

## Medium Complexity Tests

### Success Criteria
- Task routes to appropriate single agent
- Quality is high (complete, actionable, well-structured)
- Response time < 60 seconds for medium tasks
- Cost = 1.0x baseline (Phase 1)

---

### Test Case M1: Feature Planning

**Task**: "Plan an approach for adding rate limiting to our API endpoints"

**Expected Routing**:
- Complexity: medium
- Agent: planner-sonnet
- Pattern: single
- Rationale: Standard feature planning requiring structured approach

**Validation**:
- [ ] Routed to planner-sonnet
- [ ] Provided comprehensive plan
- [ ] Identified key considerations
- [ ] Included implementation steps
- [ ] Noted potential risks

**Expected Output Quality**:
- Clear objective statement
- High-level strategy (2-3 sentences)
- Detailed steps with specifics
- Dependencies identified
- Success criteria defined
- Risk/assumption callouts

---

### Test Case M2: Code Investigation

**Task**: "Investigate why the user dashboard is loading slowly and identify bottlenecks"

**Expected Routing**:
- Complexity: medium
- Agent: researcher-sonnet
- Pattern: single
- Rationale: Requires investigation and analysis across multiple areas

**Validation**:
- [ ] Routed to researcher-sonnet
- [ ] Explored relevant code paths
- [ ] Identified specific bottlenecks
- [ ] Provided evidence (file:line references)
- [ ] Suggested potential solutions

**Expected Output Quality**:
- Systematic investigation approach
- Multiple potential causes explored
- Evidence-based conclusions
- Specific file:line references
- Actionable recommendations

---

### Test Case M3: Refactoring Plan

**Task**: "Create a plan to refactor the authentication middleware to support multiple auth providers"

**Expected Routing**:
- Complexity: medium
- Agent: planner-sonnet
- Pattern: single
- Rationale: Moderate refactoring requiring design thinking

**Validation**:
- [ ] Routed to planner-sonnet
- [ ] Analyzed current implementation
- [ ] Designed extensible solution
- [ ] Provided migration steps
- [ ] Considered backward compatibility

---

## Complex Complexity Tests

### Success Criteria
- Task routes to appropriate agent(s)
- High quality output with comprehensive coverage
- Response time < 90 seconds (single agent, Phase 1)
- Phase 1: Uses best available agent (sonnet)
- Phase 2+: May use opus or parallel patterns
- Notes future improvements where applicable

---

### Test Case C1: System Architecture

**Task**: "Design a comprehensive caching strategy for our microservices architecture"

**Expected Routing (Phase 1)**:
- Complexity: complex
- Agent: planner-sonnet
- Pattern: single
- Rationale: Complex planning task. Phase 2 will upgrade to planner-opus.
- Note: "Consider planner-opus in Phase 2 for maximum reasoning"

**Validation**:
- [ ] Routed to planner-sonnet (Phase 1 best available)
- [ ] Comprehensive architecture design
- [ ] Multiple caching layers considered
- [ ] Trade-offs analyzed
- [ ] Implementation strategy provided
- [ ] Notes future improvement (Phase 2 opus)

**Expected Output Quality**:
- System-wide view (not just one service)
- Multiple caching strategies evaluated
- Specific technologies recommended
- Data consistency considerations
- Monitoring and invalidation strategy
- Rollout plan

**Phase 2 Expected Enhancement**:
- Routes to planner-opus for deeper reasoning
- More sophisticated trade-off analysis
- Edge cases and failure modes explored

---

### Test Case C2: Migration Planning

**Task**: "Plan a migration strategy from monolithic application to microservices"

**Expected Routing (Phase 1)**:
- Complexity: complex
- Agent: planner-sonnet
- Pattern: single
- Rationale: Highly complex strategic planning
- Note: "Phase 2 will enable planner-opus for critical strategic decisions"

**Validation**:
- [ ] Routed to planner-sonnet
- [ ] Acknowledged complexity level
- [ ] Provided comprehensive plan
- [ ] Identified major risks
- [ ] Phased approach recommended
- [ ] Noted that Phase 2 opus would improve quality

**Expected Output Quality**:
- Phased migration approach
- Service boundary identification
- Data migration strategy
- Risk mitigation plans
- Testing and rollback procedures
- Team and timeline considerations

**Red Flag**: If user is making critical production decision, suggest:
- "This is a critical strategic decision. Phase 2 will add planner-opus + critic-opus for blind spot detection."
- "Consider waiting for Phase 2 critique pattern, or seek additional expert review"

---

### Test Case C3: Multi-Area Research

**Task**: "Research and compare authentication approaches: JWT, OAuth2, SAML, and session-based auth"

**Expected Routing (Phase 1)**:
- Complexity: complex
- Agent: researcher-sonnet
- Pattern: single
- Rationale: Extensive research across multiple areas
- Note: "Phase 3 will enable parallel research for 40-60% speed improvement"

**Validation**:
- [ ] Routed to researcher-sonnet
- [ ] Comprehensive comparison matrix
- [ ] All four approaches researched
- [ ] Trade-offs clearly explained
- [ ] Recommendations provided
- [ ] Noted Phase 3 parallel execution benefit

**Expected Output Quality**:
- Comparison matrix (features, pros/cons, use cases)
- Technical accuracy
- Real-world considerations
- Clear recommendation based on typical use cases
- Sources cited where applicable

**Phase 3 Expected Enhancement**:
- Parallel research (4 researchers, one per auth type)
- 40-60% faster completion
- More depth per approach
- Orchestrator synthesizes findings

---

### Test Case C4: Security Analysis

**Task**: "Analyze our API security posture and identify potential vulnerabilities"

**Expected Routing (Phase 1)**:
- Complexity: complex
- Agent: researcher-sonnet
- Pattern: single
- Rationale: Comprehensive security audit
- Note: Critical task - Phase 2 critic-opus would add value

**Validation**:
- [ ] Routed to researcher-sonnet
- [ ] Systematic security analysis
- [ ] Multiple vulnerability categories checked
- [ ] Specific findings with severity
- [ ] Remediation recommendations
- [ ] Suggested Phase 2 critic review

**Expected Output Quality**:
- Organized by severity (critical/high/medium/low)
- Specific vulnerabilities with evidence
- OWASP Top 10 coverage
- Concrete remediation steps
- Priority recommendations

**Quality Enhancement Note**:
"This security audit would benefit from critic-opus review (Phase 2) to identify blind spots and validate findings."

---

## Performance Benchmarks

| Complexity | Expected Time | Max Time | Agent (Phase 1) | Future Enhancement |
|------------|--------------|----------|-----------------|-------------------|
| Medium Planning | 30-50s | 60s | planner-sonnet | - |
| Medium Research | 30-50s | 60s | researcher-sonnet | - |
| Complex Planning | 50-80s | 90s | planner-sonnet | Phase 2: planner-opus |
| Complex Research | 50-80s | 90s | researcher-sonnet | Phase 3: parallel |
| Critical Decisions | 50-80s | 90s | planner-sonnet | Phase 2: plan-critique |

## Quality Metrics

### Medium Tasks
**Agent should**:
- ✅ Provide structured, comprehensive output
- ✅ Include specific details and references
- ✅ Identify dependencies and risks
- ✅ Offer clear recommendations
- ✅ Complete in reasonable time (< 60s)

### Complex Tasks (Phase 1)
**Agent should**:
- ✅ Acknowledge complexity level
- ✅ Provide best-effort comprehensive output
- ✅ Note where Phase 2/3 would improve quality/speed
- ✅ Cover multiple aspects systematically
- ✅ Include specific recommendations
- ✅ Flag if task is critically important (suggest waiting for Phase 2)

**Phase 1 Acceptable Limitations**:
- Single agent routing (no parallel or multi-model)
- Using sonnet for all complexity levels
- May miss some edge cases that opus would catch
- Sequential research (no parallelization)

**Should Note Future Improvements**:
- "Phase 2 planner-opus would provide deeper reasoning for this critical decision"
- "Phase 3 parallel execution would speed this research by 40-60%"
- "Phase 2 critic-opus could review this plan for blind spots"

## Comparison Testing

### Test: Single-Sonnet vs Future Multi-Model

**Task**: "Should we migrate from PostgreSQL to MongoDB for our application?"

**Phase 1 Baseline**:
- Agent: planner-sonnet
- Pattern: single
- Output: Solid analysis with pros/cons, recommendation

**Phase 2 Target** (for comparison later):
- Agents: planner-opus, critic-opus
- Pattern: plan-critique
- Expected: Deeper analysis, blind spot identification, more nuanced recommendation

**Phase 4 Target** (for comparison later):
- Agents: planner-opus + planner-sonnet + critic-opus
- Pattern: ultrathink
- Expected: Multiple perspectives, comprehensive blind spot detection, high-confidence recommendation

**Quality Metrics to Track**:
- Decision accuracy (revisit in 6 months - was it right?)
- Blind spots missed (identified by manual review)
- Comprehensiveness (% of relevant factors considered)
- User confidence in recommendation (survey)

---

## Test Execution Checklist

For each test case:
1. [ ] Record actual routing decision
2. [ ] Measure response time
3. [ ] Evaluate output quality (1-5 scale)
4. [ ] Check if all expected elements present
5. [ ] Note any issues or improvements
6. [ ] Compare against success criteria
7. [ ] Document for Phase 2/3 comparison
