# Human in the loop and persistence with LangGraph

```bash
uv sync
uv run main.py
```

## Lessons and commits

Each lecture of the "Persistence" section has its own commit on this branch. Check one out to get the code as it is at the end of that lecture.

| Lecture | What it adds | Commit |
|---|---|---|
| MemorySaver + Interrupts = Human In The Loop | The graph, `InMemorySaver` checkpointer, `interrupt()` in `human_feedback` | [`2c366dc`](https://github.com/emarco177/langgraph-course/commit/2c366dc2419d4e1f92f3d9262b5a54cfcfefbb77) |
| Resuming with Command + Inspecting State | Run on a thread, resume with `Command(resume=...)`, route with `Command(goto=...)`, `get_state` / `get_state_history` | [`9495802`](https://github.com/emarco177/langgraph-course/commit/9495802f43402551bb2715cc2044cca584b845c8) |
| SqliteSaver | Persist the checkpoints in a local SQLite file, thread 777 | the latest commit on this branch |

```bash
git checkout 2c366dc   # code at the end of a lecture
```

See what the checkpointer saved for a thread (step, source, state, writes):

```bash
uv run inspect_checkpoints.py 777
```
