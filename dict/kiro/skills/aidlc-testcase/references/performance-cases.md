# Performance Cases — Reference File

Used to generate **Performance group** (Phase 4.8).

Only apply when feature has explicit performance requirements, high traffic, or processes large data. Omit if spec doesn't mention performance.

---

## Page Load Time

| Case | Description | Typical benchmark | Priority |
|------|-------|----------------------|----------|
| Load page first time (cold load) | Load with empty cache | < 3s | P1 |
| Load page after cache | Subsequent load | < 1s | P2 |
| Load on slow connection | Simulate 3G (1-2 Mbps) | < 8s | P2 |
| Time to Interactive (TTI) | Time until user can interact | < 5s | P1 |

> If spec has specific SLA (e.g., "load in 2s"), use that instead of benchmarks above.

---

## API Response Time

| Case | Description | Typical benchmark | Priority |
|------|-------|----------------------|----------|
| API search/filter normal dataset | Response with typical dataset size | < 500ms | P1 |
| API search/filter large dataset | Dataset 100K+ records | < 2s | P1 |
| API submit simple form | POST without heavy processing | < 1s | P1 |
| API generate report/export | Processing and file generation | < 10s or async | P2 |

---

## Large Dataset Handling

| Case | Description | Priority |
|------|-------|----------|
| List with 1000+ records | Pagination works, no crash, acceptable load time | P1 |
| Search in large dataset | Search returns results within SLA | P1 |
| Export all records | Export 10K+ records → no timeout, file correct | P2 |
| Display large file attachment | Preview or download 100MB+ file | P2 |
| Import large file | Import CSV 10K+ rows → correct handling, no crash | P2 |

---

## Concurrent Users

| Case | Description | Priority |
|------|-------|----------|
| N users viewing list simultaneously | Concurrent load, no impact on each other | P2 |
| N users submit form simultaneously | Race condition: no duplicate records | P2 |
| N users searching simultaneously | Search not slow under concurrent load | P2 |
| Traffic spike | Sudden traffic surge → system doesn't crash | P2 |

> N = from requirement; if absent, use reasonable value from context (e.g., 50 concurrent users)

---

## Pagination & Infinite Scroll

| Case | Description | Priority |
|------|-------|----------|
| Navigate page 1 → page N | Page N load time not significantly slower than page 1 | P2 |
| Scroll to end of long list | No memory leak, no slowdown over time | P2 |
| Jump to middle page (e.g., page 50/100) | No need to load all pages first | P2 |

---

## File Upload & Download

| Case | Description | Priority |
|------|-------|----------|
| Upload large file (near max size) | Progress indicator accurate, completes reasonably | P1 |
| Download large file | Download doesn't timeout, stable speed | P1 |
| Upload multiple files simultaneously | Concurrent upload, no conflict | P2 |

---

## Real-time Features (if applicable)

| Case | Description | Priority |
|------|-------|----------|
| WebSocket connection stable | Connection doesn't drop after long time | P1 |
| Receive notification realtime | Latency from trigger → display notification | P2 |
| Dashboard auto-refresh | Data refreshes on interval, no memory leak | P2 |

---

## Client-side Resource Usage

| Case | Description | Priority |
|------|-------|----------|
| Memory usage with long use | After 1 hour continuous use → no significant memory leak | P3 |
| CPU spike processing | Heavy task processing doesn't freeze UI | P2 |
| Battery drain (mobile) | Feature doesn't drain battery abnormally | P3 |

---

## Notes

- Performance cases usually **no absolute pass/fail** — need threshold from spec or SLA
- If spec lacks SLA → record typical benchmark in Notes, don't leave Expected Results blank
- Design Method: `ST` for multi-step test; `EG` for single-trigger test
- Usually P2 or P3 unless spec has specific SLA or feature high-traffic → P1
