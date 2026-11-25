import sqlite3
import sys

from langgraph.checkpoint.sqlite import SqliteSaver

thread_id = sys.argv[1] if len(sys.argv) > 1 else "777"

conn = sqlite3.connect(database="checkpoints.sqlite", check_same_thread=False)
memory = SqliteSaver(conn=conn)

checkpoints = list(memory.list(config={"configurable": {"thread_id": thread_id}}))

for checkpoint_tuple in reversed(checkpoints):
    print("step:  ", checkpoint_tuple.metadata["step"])
    print("source:", checkpoint_tuple.metadata["source"])
    print("state: ", checkpoint_tuple.checkpoint["channel_values"])
    for task_id, channel, value in checkpoint_tuple.pending_writes:
        print("write: ", channel, "=", value)
    print()
