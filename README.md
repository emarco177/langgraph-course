# Parallel execution

Node `a` fans out to `b` and `c`, and both fan in to `d`. `b` and `c` run in the same super-step, so they run in
parallel. The nodes are plain functions: no `async def` and no `asyncio`.

```bash
uv sync
uv run async.py
```

Each node sleeps for one second, so the whole graph takes about three seconds, not four. The run also writes the
graph's picture to `async.png`.

To see the run in LangSmith, add a `.env` file:

```bash
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=...
LANGSMITH_PROJECT=parallel-execution
```
