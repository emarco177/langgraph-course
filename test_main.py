import os
import unittest
from unittest.mock import patch

from langchain_core.messages import AIMessage

# The provider clients check for keys at import time. All calls are mocked below.
with patch.dict(os.environ, OPENAI_API_KEY="test", TAVILY_API_KEY="test"):
    import main


def research(*ids):
    return AIMessage(
        content="",
        tool_calls=[
            {
                "name": "AnswerQuestion" if id_.startswith("draft") else "ReviseAnswer",
                "args": {"search_queries": ["example"], "answer": "draft"},
                "id": id_,
            }
            for id_ in ids
        ],
    )


class ResearchLoopTests(unittest.TestCase):
    def run_graph(self, draft, *revisions):
        with (
            patch("main.first_responder") as first,
            patch("main.revisor") as revisor,
            patch("tool_executor.tavily_tool") as search,
            patch.object(main, "MAX_ITERATIONS", 2),
        ):
            first.invoke.return_value = draft
            revisor.invoke.side_effect = revisions
            search.batch.return_value = [{"content": "evidence"}]
            result = main.graph.invoke({"messages": [("user", "Question")]})
            self.assertEqual(revisor.invoke.call_count, len(revisions))
            return result["messages"][-1], search.batch.call_count

    def test_plain_draft_finishes_without_research(self):
        last, calls = self.run_graph(AIMessage(content="answer"))
        self.assertEqual(last.content, "answer")
        self.assertEqual(calls, 0)

    def test_plain_revision_finishes_early(self):
        last, calls = self.run_graph(research("draft"), AIMessage(content="done"))
        self.assertEqual(last.content, "done")
        self.assertEqual(calls, 1)

    def test_parallel_calls_share_one_round(self):
        last, calls = self.run_graph(
            research("draft1", "draft2", "draft3"),
            research("revision"),
            AIMessage(content="done"),
        )
        self.assertEqual(last.content, "done")
        self.assertEqual(calls, 4)

    def test_pending_calls_stop_at_round_limit(self):
        _, calls = self.run_graph(
            research("draft"), research("revision1"), research("revision2")
        )
        self.assertEqual(calls, 2)
