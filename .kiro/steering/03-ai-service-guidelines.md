---
inclusion: auto
name: ai-service-guidelines
description: Panduan development AI Service Python untuk proyek Logistik Bencana AI
---

# 🤖 AI Service Development Guidelines - Python

## 📖 Referensi Utama

**Dokumen PRD**: `Paket_Dokumen_Logistik_Bencana_AI/04_PRD_AI_Service_Python.docx`

**Prompt Range**: A1 - A6 (lihat dokumen 05_Paket_Prompt_Eksekusi.docx)

## 🎯 Tanggung Jawab AI Service Team

AI Service bertanggung jawab untuk:
1. Route optimization algorithms
2. Priority scoring system
3. Demand forecasting
4. ML model training & inference
5. Performance optimization
6. API untuk backend integration

## 🏗️ Stack Teknologi

- **Language**: Python 3.10+
- **Framework**: FastAPI / Flask
- **ML Libraries**: scikit-learn, pandas, numpy
- **Optimization**: OR-Tools, scipy
- **Database**: PostgreSQL (untuk model storage)
- **Caching**: Redis (untuk results caching)
- **Queue**: Celery (untuk async tasks)

## 📋 Checklist Sebelum Coding

Sebelum implement algorithm/model:

1. ✅ Baca rumus algoritma di **PRD Induk Section 6**
2. ✅ Pahami bobot scoring system
3. ✅ Check input/output format di API contract
4. ✅ Review performance requirements
5. ✅ Understand business constraints

## 🧮 Core Algorithms

### 1. Priority Scoring

**Formula** (dari PRD Induk):
```
Priority Score = (Severity × W1) + (Urgency × W2) + (Population × W3)
```

Bobot default (menunggu approval):
- W1 (Severity): 0.4
- W2 (Urgency): 0.35
- W3 (Population): 0.25

**Implementation Guidelines**:
- Normalize all inputs to 0-1 range
- Validate weights sum to 1.0
- Handle edge cases (zero population, etc.)
- Return confidence score

### 2. Route Optimization

**Objective**: Minimize total delivery time while maximizing priority-weighted coverage

**Constraints**:
- Vehicle capacity
- Time windows
- Road conditions
- Fuel/range limitations

**Algorithm**: 
- Base: Genetic Algorithm atau Simulated Annealing
- Library: OR-Tools VRP solver
- Fallback: Nearest Neighbor with improvements

**Performance Target**:
- < 5 seconds untuk 50 locations
- < 30 seconds untuk 200 locations

### 3. Demand Forecasting

**Input**: Historical disaster data, population density, season, time

**Output**: Predicted demand per category (food, water, medical, etc.)

**Method**:
- Time series analysis
- Regression models
- Consider external factors (weather, accessibility)

## 🔌 API Design

### Endpoint Structure

```python
# Route optimization
POST /api/v1/optimize-route
{
  "warehouse_location": {"lat": float, "lng": float},
  "disaster_locations": [
    {
      "id": int,
      "lat": float,
      "lng": float,
      "priority_score": float,
      "demand": {...}
    }
  ],
  "vehicle_capacity": {...},
  "constraints": {...}
}

Response:
{
  "optimized_sequence": [int],
  "estimated_time": float,
  "coverage_percentage": float,
  "route_coordinates": [[float, float]]
}
```

### Error Handling

```python
# Custom exceptions
class OptimizationError(Exception):
    pass

class InfeasibleSolutionError(OptimizationError):
    pass

# Return structured errors
{
  "error": "optimization_failed",
  "message": "No feasible solution found",
  "details": {...}
}
```

## 🧪 Testing Requirements

### Unit Tests

- Test each algorithm component
- Test edge cases (empty input, single location, etc.)
- Test constraint validation
- Test score calculations

### Integration Tests

- Test full optimization pipeline
- Test API endpoints
- Test with realistic datasets

### Performance Tests

- Benchmark dengan different dataset sizes
- Memory usage profiling
- Latency measurements

**Coverage Target**: > 85%

## 📊 Model Management

### Training

- Use representative disaster data
- Validation split: 80/20
- Cross-validation untuk parameter tuning
- Document hyperparameters

### Versioning

- Version models dengan timestamps
- Track performance metrics
- A/B testing untuk new models
- Rollback capability

### Monitoring

- Track prediction accuracy
- Monitor inference time
- Log anomalies
- Alert on performance degradation

## ⚡ Performance Optimization

### Strategies

1. **Caching**
   - Cache frequent route calculations
   - Cache scoring results
   - TTL based on data volatility

2. **Async Processing**
   - Long-running optimizations via queue
   - Return job ID, poll for results
   - Websocket untuk real-time updates

3. **Algorithm Optimization**
   - Early termination conditions
   - Heuristics untuk initial solutions
   - Parallel processing where possible

4. **Database Optimization**
   - Index frequently queried fields
   - Batch database operations
   - Use connection pooling

## 🔐 Security Considerations

- Validate all inputs
- Rate limiting per client
- API key authentication
- Input sanitization
- Prevent injection attacks
- Log security events

## 📝 Code Standards

### File Structure

```
ai-service/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app
│   ├── routers/
│   │   ├── optimize.py
│   │   └── scoring.py
│   ├── algorithms/
│   │   ├── route_optimizer.py
│   │   ├── priority_scorer.py
│   │   └── forecaster.py
│   ├── models/
│   │   └── schemas.py       # Pydantic models
│   └── utils/
│       ├── validators.py
│       └── helpers.py
├── tests/
├── requirements.txt
└── config.py
```

### Naming Convention

- **Files**: snake_case (`route_optimizer.py`)
- **Classes**: PascalCase (`RouteOptimizer`)
- **Functions**: snake_case (`calculate_priority`)
- **Constants**: UPPER_SNAKE_CASE (`MAX_ITERATIONS`)

### Documentation

```python
def optimize_route(locations, constraints):
    """
    Optimize delivery route using genetic algorithm.
    
    Args:
        locations (List[Location]): List of disaster locations
        constraints (Dict): Vehicle and time constraints
        
    Returns:
        OptimizedRoute: Route with sequence and metadata
        
    Raises:
        InfeasibleSolutionError: If no solution found
        
    Example:
        >>> route = optimize_route(locations, constraints)
        >>> print(route.sequence)
    """
    pass
```

## 🐳 Containerization

### Docker

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Docker Compose

Include services:
- Python app
- Redis
- PostgreSQL (optional)

## 📈 Monitoring & Logging

### Logging

```python
import logging

logger = logging.getLogger(__name__)

# Log levels
logger.debug("Detailed debug info")
logger.info("Route optimization started")
logger.warning("Optimization took longer than expected")
logger.error("Failed to find feasible solution")
```

### Metrics

Track:
- Request count & latency
- Algorithm execution time
- Success/failure rates
- Resource usage (CPU, memory)

## ⚠️ Common Pitfalls

Hindari:

- ❌ Infinite loops dalam optimization
- ❌ Memory leaks dengan large datasets
- ❌ Blocking operations di main thread
- ❌ Hardcoded thresholds (gunakan config)
- ❌ Missing validation
- ❌ Poor error messages

## 🚀 Deployment Checklist

- [ ] All tests passing
- [ ] Performance benchmarks met
- [ ] API documentation updated
- [ ] Environment variables configured
- [ ] Logging configured
- [ ] Monitoring setup
- [ ] Health check endpoint working
- [ ] Load testing completed

## 🔗 Integration dengan Backend

### Communication

Backend akan call AI Service via HTTP:

```python
# Health check endpoint
GET /health
Response: {"status": "healthy", "version": "1.0.0"}

# Main endpoints (authenticated)
POST /api/v1/optimize-route
POST /api/v1/calculate-priority
POST /api/v1/forecast-demand
```

### Timeout Handling

- Set reasonable timeouts (30-60s)
- Return partial results if needed
- Queue long-running tasks

## 📞 Reference ke PRD

Saat implement feature, selalu reference:

1. **Algoritma & Rumus**: PRD Induk Section 6
2. **API Contracts**: PRD Induk Section 8
3. **Performance Requirements**: PRD AI Service (04)
4. **Test Cases**: PRD Induk Section 11
5. **Business Rules**: PRD Induk Section 5

---

**Remember**: AI Service adalah otak dari sistem. Accuracy dan performance adalah kunci!
