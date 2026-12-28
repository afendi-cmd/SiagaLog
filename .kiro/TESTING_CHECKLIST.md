# ✅ Testing Checklist - Proyek Logistik Bencana AI

> Panduan lengkap untuk testing requirements di semua layer

---

## 🎯 Testing Philosophy

**"If it's not tested, it's broken"**

- Write tests BERSAMAAN dengan code, bukan "nanti"
- Test coverage minimum: 80%
- Setiap bug fix HARUS ada test yang prevent regression
- Critical features HARUS ada integration test

---

## 📊 Testing Pyramid

```
         /\
        /  \  E2E Tests (5%)
       /____\
      /      \  Integration Tests (25%)
     /________\
    /          \  Unit Tests (70%)
   /____________\
```

---

## 🔧 Backend Testing (Laravel)

### Setup

```bash
# Install dependencies
composer require --dev phpunit/phpunit
composer require --dev pestphp/pest  # Optional

# Run tests
php artisan test

# With coverage
php artisan test --coverage

# Specific test
php artisan test --filter=DisasterTest
```

### Unit Tests (70% coverage)

**Test**: Models, Services, Helpers, Utilities

#### Checklist per Model:

```php
// tests/Unit/Models/DisasterTest.php

✅ Relationships
   [ ] belongsTo relationships work
   [ ] hasMany relationships work
   [ ] many-to-many relationships work

✅ Attributes
   [ ] Fillable attributes correct
   [ ] Guarded attributes protected
   [ ] Casts work correctly
   [ ] Default values correct

✅ Accessors/Mutators
   [ ] Accessors return correct format
   [ ] Mutators transform correctly

✅ Scopes
   [ ] Query scopes work
   [ ] Dynamic scopes work

✅ Methods
   [ ] Business logic methods work
   [ ] Edge cases handled
```

#### Checklist per Service Class:

```php
// tests/Unit/Services/PriorityCalculatorTest.php

✅ Core Functionality
   [ ] Main method works with valid input
   [ ] Returns correct format
   [ ] Calculations are accurate

✅ Edge Cases
   [ ] Handles zero values
   [ ] Handles null values
   [ ] Handles extreme values
   [ ] Handles invalid input

✅ Error Handling
   [ ] Throws correct exceptions
   [ ] Error messages clear
   [ ] Validation works
```

### Feature Tests (25% coverage)

**Test**: API Endpoints, Full Request/Response Cycle

#### Checklist per Endpoint:

```php
// tests/Feature/Api/DisasterControllerTest.php

✅ Authentication
   [ ] Requires authentication (if protected)
   [ ] Returns 401 without token
   [ ] Works with valid token

✅ Authorization
   [ ] Correct role can access
   [ ] Wrong role gets 403
   [ ] Permission checks work

✅ Happy Path
   [ ] GET returns correct data
   [ ] POST creates resource
   [ ] PUT updates resource
   [ ] DELETE removes resource
   [ ] Response format correct
   [ ] Status codes correct

✅ Validation
   [ ] Required fields enforced
   [ ] Data types validated
   [ ] Format validation works
   [ ] Custom rules work
   [ ] Error messages clear

✅ Edge Cases
   [ ] Empty results handled
   [ ] Large datasets work
   [ ] Pagination works
   [ ] Filtering works
   [ ] Sorting works

✅ Error Cases
   [ ] 404 for not found
   [ ] 422 for validation errors
   [ ] 500 handled gracefully
   [ ] Database errors handled
```

### Integration Tests (5% coverage)

**Test**: External Service Integration

```php
// tests/Integration/AiServiceIntegrationTest.php

✅ AI Service Communication
   [ ] Can connect to AI service
   [ ] Request format correct
   [ ] Response parsing works
   [ ] Timeout handled
   [ ] Service unavailable handled
   [ ] Error responses handled
```

### Database Tests

```php
// tests/Feature/Database/MigrationsTest.php

✅ Migrations
   [ ] All migrations run successfully
   [ ] Rollback works
   [ ] No duplicate migrations
   [ ] Foreign keys work

✅ Seeders
   [ ] Seeders run without errors
   [ ] Data format correct
   [ ] Relationships seeded correctly
```

---

## 📱 Frontend Testing (Expo/React Native)

### Setup

```bash
# Install dependencies
npm install --save-dev jest @testing-library/react-native
npm install --save-dev @testing-library/jest-native

# Run tests
npm test

# Watch mode
npm test -- --watch

# Coverage
npm test -- --coverage
```

### Unit Tests (60% coverage)

**Test**: Components, Hooks, Utils

#### Checklist per Component:

```javascript
// __tests__/components/DisasterCard.test.js

✅ Rendering
   [ ] Renders without crashing
   [ ] Renders with props correctly
   [ ] Renders different states (loading, error, empty)
   [ ] Conditional rendering works

✅ User Interaction
   [ ] Button clicks work
   [ ] Form inputs work
   [ ] Touch events work
   [ ] Gestures work (if applicable)

✅ Props
   [ ] Required props work
   [ ] Optional props work
   [ ] Default props correct
   [ ] Prop types validated

✅ State Management
   [ ] State updates correctly
   [ ] Side effects work (useEffect)
   [ ] Context updates work
```

#### Checklist per Hook:

```javascript
// __tests__/hooks/useDisasters.test.js

✅ Functionality
   [ ] Returns correct initial state
   [ ] API call triggered correctly
   [ ] Loading state works
   [ ] Success state works
   [ ] Error state works
   [ ] Data transformed correctly

✅ Dependencies
   [ ] Re-fetches on dependency change
   [ ] Cleanup works
```

#### Checklist per Util:

```javascript
// __tests__/utils/formatters.test.js

✅ Core Logic
   [ ] Returns correct output for valid input
   [ ] Handles edge cases
   [ ] Handles invalid input
   [ ] Error handling works
```

### Integration Tests (30% coverage)

**Test**: User Flows, Screen Navigation

```javascript
// __tests__/flows/CreateDisaster.test.js

✅ User Flow
   [ ] Can navigate to screen
   [ ] Can fill form
   [ ] Validation works
   [ ] Can submit
   [ ] Success message shown
   [ ] Navigates to correct screen
   [ ] Data persisted

✅ Error Flow
   [ ] Network error handled
   [ ] Server error handled
   [ ] Validation error shown
   [ ] Can retry
```

### E2E Tests (10% coverage)

**Test**: Critical Paths

```javascript
// e2e/critical-paths.test.js

✅ Critical Flows
   [ ] Login flow works
   [ ] Create disaster flow works
   [ ] View map flow works
   [ ] Optimize route flow works
   [ ] Logout flow works
```

### Component Tests Specific Checks

#### Map Component:
```javascript
✅ Map Functionality
   [ ] Renders map correctly
   [ ] Markers show correctly
   [ ] Custom markers work
   [ ] Clustering works
   [ ] Route visualization works
   [ ] Pan/zoom works
   [ ] Location tracking works
```

#### Form Component:
```javascript
✅ Form Functionality
   [ ] All fields render
   [ ] Validation shows inline
   [ ] Can submit valid data
   [ ] Can't submit invalid data
   [ ] Loading state during submit
   [ ] Success feedback shown
   [ ] Error feedback shown
   [ ] Can clear/reset form
```

---

## 🤖 AI Service Testing (Python)

### Setup

```bash
# Install dependencies
pip install pytest pytest-cov pytest-mock pytest-asyncio

# Run tests
pytest

# With coverage
pytest --cov=app tests/

# Specific test
pytest tests/test_optimizer.py

# Verbose
pytest -v
```

### Unit Tests (70% coverage)

**Test**: Algorithms, Functions, Classes

#### Checklist per Algorithm:

```python
# tests/unit/test_priority_calculator.py

✅ Core Functionality
   [ ] Correct output for valid input
   [ ] Formula implemented correctly
   [ ] Weights applied correctly
   [ ] Normalization works

✅ Edge Cases
   [ ] Zero values handled
   [ ] Extreme values handled
   [ ] Missing data handled
   [ ] Invalid weights rejected

✅ Performance
   [ ] Runs within time limit
   [ ] Memory usage acceptable
```

#### Route Optimization Tests:

```python
# tests/unit/test_route_optimizer.py

✅ Algorithm Correctness
   [ ] Finds valid solution
   [ ] Respects constraints
   [ ] Optimizes objective
   [ ] Deterministic (or controlled randomness)

✅ Constraints
   [ ] Vehicle capacity respected
   [ ] Time windows respected
   [ ] Distance limits respected
   [ ] Priority ordering influences result

✅ Edge Cases
   [ ] Single location works
   [ ] No feasible solution handled
   [ ] All locations same priority
   [ ] Insufficient capacity handled

✅ Performance Benchmarks
   [ ] 10 locations < 1s
   [ ] 50 locations < 5s
   [ ] 200 locations < 30s
```

#### ML Model Tests:

```python
# tests/unit/test_demand_forecaster.py

✅ Model Functionality
   [ ] Model loads correctly
   [ ] Prediction format correct
   [ ] Feature engineering works
   [ ] Preprocessing consistent

✅ Model Quality
   [ ] Prediction accuracy acceptable
   [ ] No bias detected
   [ ] Confidence scores reasonable
   [ ] Handles unseen data

✅ Edge Cases
   [ ] Missing features handled
   [ ] Out-of-range values handled
   [ ] Invalid input rejected
```

### Integration Tests (20% coverage)

**Test**: API Endpoints

```python
# tests/integration/test_api.py

✅ Endpoint Tests
   [ ] Health check works
   [ ] Authentication works
   [ ] Request validation works
   [ ] Response format correct
   [ ] Error responses correct
   [ ] Rate limiting works

✅ Full Pipeline
   [ ] Input → Algorithm → Output works
   [ ] Database integration works
   [ ] Cache integration works
   [ ] Queue integration works
```

### Performance Tests (10% coverage)

```python
# tests/performance/test_benchmarks.py

✅ Benchmarks
   [ ] Response time measured
   [ ] Throughput measured
   [ ] Memory usage tracked
   [ ] CPU usage tracked
   [ ] Meets performance targets
```

---

## 🔗 Integration Testing (Cross-Service)

### Backend ↔ AI Service

```php
// tests/Integration/BackendAiIntegrationTest.php

✅ Communication
   [ ] Backend can call AI service
   [ ] Request format matches contract
   [ ] Response parsing works
   [ ] Error handling works
   [ ] Timeout handling works
```

### Frontend ↔ Backend

```javascript
// __tests__/integration/ApiIntegration.test.js

✅ API Integration
   [ ] Can authenticate
   [ ] Can fetch data
   [ ] Can create resources
   [ ] Can update resources
   [ ] Can delete resources
   [ ] Error responses handled
   [ ] Loading states work
```

### Contract Testing

```yaml
✅ API Contracts
   [ ] Endpoints match documentation
   [ ] Request schemas match
   [ ] Response schemas match
   [ ] Error schemas match
   [ ] Status codes match

Tool: Pact, Postman, or manual verification
```

---

## 🎯 Test Coverage Requirements

### Minimum Coverage by Layer:

| Layer | Minimum Coverage | Target Coverage |
|-------|------------------|-----------------|
| Backend Models | 80% | 90%+ |
| Backend Services | 85% | 95%+ |
| Backend Controllers | 70% | 80%+ |
| Frontend Components | 70% | 80%+ |
| Frontend Hooks | 80% | 90%+ |
| Frontend Utils | 85% | 95%+ |
| AI Algorithms | 90% | 95%+ |
| AI API | 70% | 80%+ |

### Critical Paths: 100% Coverage Required

- Authentication flow
- Priority calculation
- Route optimization
- Payment/transaction (jika ada)
- Security-critical operations

---

## ✅ Pre-Commit Checklist

```bash
Before every commit:

[ ] All tests pass locally
[ ] No skipped tests (unless documented why)
[ ] Coverage didn't drop
[ ] No console.log / dd() left in code
[ ] Linter passes
[ ] No TypeScript errors (if using TS)
```

---

## ✅ Pre-PR Checklist

```bash
Before creating Pull Request:

[ ] All tests pass in CI
[ ] Coverage meets minimum
[ ] New features have tests
[ ] Bug fixes have regression tests
[ ] Integration tests pass
[ ] Manual testing done
[ ] Documentation updated
```

---

## ✅ Pre-Deploy Checklist

```bash
Before deploying to production:

[ ] All tests pass
[ ] E2E tests pass
[ ] Performance tests pass
[ ] Load tests pass (if applicable)
[ ] Security tests pass
[ ] UAT approved
[ ] Rollback plan ready
```

---

## 🐛 When You Find a Bug

```bash
Bug Fix Workflow:

1. [ ] Write a failing test that reproduces the bug
2. [ ] Fix the bug
3. [ ] Verify the test now passes
4. [ ] Run full test suite
5. [ ] Commit with message: "fix: description of bug"
```

---

## 📝 Test Naming Conventions

### Backend (Laravel/PHP)

```php
// test_method_scenario_expectedBehavior

test_calculate_priority_with_valid_input_returns_correct_score()
test_create_disaster_without_auth_returns_401()
test_optimize_route_with_no_locations_throws_exception()
```

### Frontend (JavaScript)

```javascript
// describe > it pattern

describe('DisasterCard', () => {
  it('renders disaster name correctly', () => { ... });
  it('shows loading state when fetching', () => { ... });
  it('handles click event', () => { ... });
});
```

### AI Service (Python)

```python
# test_function_scenario_expected

def test_calculate_priority_valid_input_returns_float():
def test_optimize_route_no_feasible_solution_raises_error():
def test_forecast_demand_missing_data_uses_defaults():
```

---

## 🚨 Common Testing Mistakes

### ❌ DON'T:

1. Skip tests ("akan test nanti")
2. Test implementation details
3. Write fragile tests (dependent on specific timing, order, etc.)
4. Mock everything (too much mocking = not testing reality)
5. Write tests that depend on external services without mocks
6. Ignore flaky tests
7. Test framework code (Laravel's save(), React's useState(), etc.)

### ✅ DO:

1. Test behavior, not implementation
2. Test edge cases and errors
3. Write clear, descriptive test names
4. Keep tests fast
5. Mock external dependencies
6. Test user-facing behavior
7. Write tests first (TDD) or immediately after feature

---

## 🎓 Testing Resources

### Laravel
- Official Docs: https://laravel.com/docs/testing
- Pest: https://pestphp.com/docs/getting-started
- PHPUnit: https://phpunit.de/documentation.html

### React Native
- Testing Library: https://callstack.github.io/react-native-testing-library/
- Jest: https://jestjs.io/docs/getting-started
- Detox (E2E): https://wix.github.io/Detox/

### Python
- pytest: https://docs.pytest.org/
- pytest-cov: https://pytest-cov.readthedocs.io/
- pytest-benchmark: https://pytest-benchmark.readthedocs.io/

---

## 💡 Pro Tips

1. **Write tests WHILE coding** - Easier than "nanti"
2. **Run tests frequently** - Catch issues early
3. **Keep tests fast** - Slow tests = ignored tests
4. **Test one thing at a time** - Easier to debug
5. **Use descriptive names** - Test name = documentation
6. **Don't skip flaky tests** - Fix them!
7. **Code coverage ≠ Quality** - 100% coverage bukan jaminan bug-free
8. **TDD when fixing bugs** - Test first, then fix

---

**Remember**: Tests are not overhead, they're insurance! 🛡️

**Last Updated**: 29 Desember 2026
