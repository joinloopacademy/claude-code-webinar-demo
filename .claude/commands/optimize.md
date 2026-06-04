Profile and optimize the function or endpoint I specify.

Analysis steps:
1. **Identify bottlenecks** — O(n²) loops, repeated DB calls, redundant computation
2. **Measure before** — add a simple timing wrapper and show estimated complexity
3. **Apply optimizations** — caching, list comprehensions, early exits, bulk operations
4. **Measure after** — show the improved version with complexity analysis
5. **Trade-offs** — note any readability vs performance trade-offs made

For FastAPI routes specifically, also check:
- N+1 query patterns
- Missing response caching headers
- Unnecessary serialization
