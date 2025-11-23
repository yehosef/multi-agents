# Test Cases: Simple Complexity

Test cases for validating simple task routing and execution.

## Success Criteria
- Task routes to single agent (researcher-sonnet or planner-sonnet)
- Response time < 30 seconds
- Answer is accurate and complete
- Cost = 1.0x baseline

## Test Case 1: Information Lookup

**Task**: "What is the current implementation of user authentication in this codebase?"

**Expected Routing**:
- Complexity: simple
- Agent: researcher-sonnet
- Pattern: single
- Rationale: Direct information lookup requiring codebase exploration

**Validation**:
- [ ] Routed to researcher-sonnet
- [ ] Found relevant authentication code
- [ ] Provided file:line references
- [ ] Completed in < 30s

**Expected Output Format**:
```
# Authentication Implementation

Found in: src/auth/authentication.py:45

Current implementation uses JWT tokens with the following flow:
1. User submits credentials
2. Server validates against database
3. JWT token generated with user claims
4. Token returned to client

Key files:
- src/auth/authentication.py:45 - Main auth logic
- src/auth/jwt_handler.py:12 - Token generation
- src/middleware/auth_middleware.py:23 - Request validation
```

---

## Test Case 2: Code Search

**Task**: "Find all uses of the UserService class"

**Expected Routing**:
- Complexity: simple
- Agent: researcher-sonnet
- Pattern: single
- Rationale: Straightforward code search task

**Validation**:
- [ ] Routed to researcher-sonnet
- [ ] Found all occurrences
- [ ] Listed with file:line references
- [ ] Completed quickly

**Expected Output Format**:
```
# UserService Usage

Found 15 occurrences across 8 files:

## Controllers
- src/controllers/user_controller.py:34 - User registration
- src/controllers/profile_controller.py:67 - Profile updates
- src/controllers/admin_controller.py:89 - Admin operations

## Services
- src/services/notification_service.py:45 - User notifications
- src/services/analytics_service.py:123 - User analytics

[... additional occurrences ...]
```

---

## Test Case 3: Concept Explanation

**Task**: "Explain how the cache invalidation works in this system"

**Expected Routing**:
- Complexity: simple
- Agent: researcher-sonnet
- Pattern: single
- Rationale: Research and explanation task

**Validation**:
- [ ] Routed to researcher-sonnet
- [ ] Provided clear explanation
- [ ] Referenced relevant code
- [ ] Identified cache strategy

**Expected Output Format**:
```
# Cache Invalidation Strategy

The system uses a time-based + event-driven hybrid approach:

## Time-Based (TTL)
- Default TTL: 5 minutes (src/cache/config.py:12)
- Configurable per cache key
- Automatic cleanup on expiration

## Event-Driven
- User update → invalidate user cache (src/services/user_service.py:89)
- Post publish → invalidate feed cache (src/services/feed_service.py:156)
- Settings change → invalidate global config (src/config/cache_invalidation.py:34)

Implementation: Redis with event listeners
```

---

## Test Case 4: Quick Planning

**Task**: "Plan a simple approach for adding email validation to the registration form"

**Expected Routing**:
- Complexity: simple
- Agent: planner-sonnet
- Pattern: single
- Rationale: Straightforward planning task with clear scope

**Validation**:
- [ ] Routed to planner-sonnet
- [ ] Provided clear steps
- [ ] Identified key considerations
- [ ] Practical and actionable

**Expected Output Format**:
```
# Email Validation Plan

## Objective
Add email validation to user registration to ensure valid email addresses

## Approach
1. Add regex validation on frontend (client-side UX)
2. Add server-side validation (security)
3. Consider email verification flow (optional enhancement)

## Steps
1. Update registration form
   - Add email regex pattern validation
   - Show clear error messages
   - File: src/components/RegistrationForm.jsx

2. Add server-side validation
   - Use email validation library (e.g., email-validator)
   - Validate before database insert
   - File: src/controllers/auth_controller.py:registration()

3. Test edge cases
   - Invalid formats
   - Duplicate emails
   - Empty strings

## Success Criteria
- Invalid emails rejected on client and server
- Clear error messages to users
- No breaking changes to existing flow

## Estimated Effort
- Implementation: 2-3 hours
- Testing: 1 hour
```

---

## Test Case 5: Status Check

**Task**: "Show me the git status of this repository"

**Expected Routing**:
- Complexity: simple
- Agent: researcher-sonnet (or direct tool use)
- Pattern: single
- Rationale: Direct command execution task

**Validation**:
- [ ] Executed git status
- [ ] Displayed results clearly
- [ ] Interpreted status appropriately

---

## Performance Benchmarks

| Test Case | Expected Time | Max Time | Agent | Cost |
|-----------|--------------|----------|-------|------|
| Information Lookup | 15-25s | 30s | researcher-sonnet | 1.0x |
| Code Search | 10-20s | 30s | researcher-sonnet | 1.0x |
| Concept Explanation | 20-30s | 40s | researcher-sonnet | 1.0x |
| Quick Planning | 15-25s | 35s | planner-sonnet | 1.0x |
| Status Check | 5-10s | 15s | researcher-sonnet | 1.0x |

## Quality Metrics

**For simple tasks, agent should**:
- ✅ Provide complete answer
- ✅ Include specific references (file:line, URLs)
- ✅ Be concise (no unnecessary elaboration)
- ✅ Complete quickly (< 30s)
- ✅ Use appropriate tools efficiently

**Red flags**:
- ❌ Overly verbose explanations
- ❌ Missing file/line references
- ❌ Incomplete answers
- ❌ Using multiple agents unnecessarily
- ❌ Taking > 40s for simple lookups
