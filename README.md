# LangGraph 🦜🕸️ – Develop LLM-Powered AI Agents

**Learn LangGraph by building real-world AI agents — ReAct, Reflection, Reflexion and Agentic RAG (Python).**

This repository is the hands-on companion to my Udemy bestseller. **Every branch is a project, every commit is a lesson.** Clone it, code along, and ship your own LangGraph agents — no toy examples, just real graphs using real APIs.

![LangGraph Logo](/static/LangGraph_OSS%20Lockup_light.png)
![LangChain Logo](/static/LangChain_OSS%20Lockup_light.png)

[![Udemy](https://img.shields.io/badge/Udemy-Course-EC5252?style=for-the-badge&logo=udemy&logoColor=white)](https://www.udemy.com/course/langgraph/?couponCode=DEC-2026)
[![Rating](https://img.shields.io/badge/Rating-4.7/5-brightgreen?style=for-the-badge)](https://www.udemy.com/course/langgraph/)
[![Students](https://img.shields.io/badge/Students-13K+-blue?style=for-the-badge)](https://www.udemy.com/course/langgraph/?couponCode=DEC-2026)

[![Twitter Follow](https://img.shields.io/twitter/follow/EdenEmarco177?style=social)](https://twitter.com/EdenEmarco177)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](LICENSE)

![LangGraph Course](banner.png)

## 💡 What You'll Build

| Project | Branch | Description |
|---------|--------|-------------|
| 🔎 [Search Agent](https://github.com/emarco177/langgraph-course/tree/project/search-agent) | `project/search-agent` | Warm-up: a web-search agent with LangChain's `create_agent` and Tavily |
| 🧠 [ReAct Agent](https://github.com/emarco177/langgraph-course/tree/project/ReAct-agent) | `project/ReAct-agent` | The classic Reason + Act loop, built node by node in LangGraph |
| 🛠️ [ReAct Agent – Function Calling](https://github.com/emarco177/langgraph-course/tree/project/ReAct-Agent-Function-Calling) | `project/ReAct-Agent-Function-Calling` | The same loop with native tool calling and `MessagesState` |
| 🪞 [Reflection Agent](https://github.com/emarco177/langgraph-course/tree/project/reflection-agent) | `project/reflection-agent` | An agent that critiques and rewrites its own output |
| 🔄 [Reflexion Agent](https://github.com/emarco177/langgraph-course/tree/project/reflexion-agent) | `project/reflexion-agent` | Self-correcting research agent: draft → search → revise with citations |
| 🤖 [Agentic RAG](https://github.com/emarco177/langgraph-course/tree/project/agentic-rag) | `project/agentic-rag` | Corrective, Self- and Adaptive RAG: routing, document grading, hallucination checks |

> ✨ **Tip:** check out a branch, then run `git log --oneline` to watch the lessons unfold commit by commit. Each branch has its own README with a lesson table.

## 📚 Course Highlights

- 🧩 **6 complete projects** — from a first agent to a self-correcting RAG system
- 🕸️ **Graph-first thinking** — state, nodes, conditional edges, loops and routing
- 🌍 **Real-world tools** — OpenAI, Tavily web search, Chroma, LangSmith tracing
- 🏭 **Production-oriented** — modular code, typed state, tests where it matters
- 🪜 **Commit-by-commit** — rewind to any lesson with `git checkout <hash>`

## 🤔 Learning Path

### Phase 1: Agent Foundations
1. 🔎 **Search Agent** — what an agent is, tools and the LLM loop
2. 🧠 **ReAct Agent** — rebuild the loop yourself as a LangGraph graph
3. 🛠️ **ReAct with Function Calling** — the modern, tool-calling version

### Phase 2: Agents That Improve Themselves
4. 🪞 **Reflection Agent** — generate → critique → revise
5. 🔄 **Reflexion Agent** — grounded self-critique with web search and citations

### Phase 3: Advanced RAG
6. 🤖 **Agentic RAG** — route, retrieve, grade, generate and self-check

## ▶️ Getting Started

### 🛠️ Prerequisites
- **This is not a beginner course** — basic software engineering concepts needed
- Familiarity with git, Python, environment variables, classes, testing and debugging
- 🐍 Python 3.10+
- 📦 [uv](https://docs.astral.sh/uv/) or [Poetry](https://python-poetry.org/) (each branch uses one of them) — but NOT conda!
- 🔑 An OpenAI API key; a [Tavily](https://tavily.com/) key for the search-based projects
- No machine learning experience needed

### ⚙️ Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/emarco177/langgraph-course.git
   cd langgraph-course
   ```

2. **Pick a project branch**
   ```bash
   git checkout project/agentic-rag   # for example
   ```

3. **Install dependencies**
   ```bash
   uv sync          # branches with uv.lock
   poetry install   # branches with poetry.lock
   ```

4. **Create a `.env` file**
   ```bash
   OPENAI_API_KEY=...
   TAVILY_API_KEY=...          # search-based projects
   LANGSMITH_API_KEY=...       # optional – LangSmith tracing
   LANGSMITH_TRACING=true      # optional
   ```

5. **Run it**
   ```bash
   uv run python main.py       # or: poetry run python main.py
   ```

6. **Follow the commits**
   - Each commit is one lesson
   - `git log --oneline` shows the progression
   - `git checkout <hash>` jumps to any lesson

## 🎯 Learning Objectives

By the end of this course, you'll be able to:

- Model an agent as a graph: state, nodes, edges and conditional routing
- Build ReAct agents from scratch and with native tool calling
- Make agents critique and improve their own output (Reflection & Reflexion)
- Build self-correcting RAG with document grading and hallucination checks
- Route between a vector store and live web search
- Trace and debug agent runs with LangSmith

## 💼 Level Up Your Career: LangJobs 🦜

Looking for your next role building agents, RAG apps or LangGraph integrations? Check the **[LangJobs.dev](https://langjobs.dev/)** board — built for the 150,000-strong AI-engineering community. Post a job or explore openings that use the exact stack you're learning here.

## 🤝 Join the Community

- 💬 **Discord** — private server for Q&A and project feedback
- 🐙 **GitHub Issues** — bugs, ideas and PRs welcome
- 🛠️ **Bonus repos** — extra templates and utilities for course alumni

> All future updates are free. Your one-time enrollment grows with the ecosystem.

## 🙏 Acknowledgements

Big thanks to the **LangChain / LangGraph** team and their excellent [documentation and tutorials](https://docs.langchain.com/oss/python/langgraph/overview) that make this course possible.

## 🌟 Support

If you find this project helpful, please consider:
- ⭐ Starring the repository
- 🐛 Reporting issues
- 💡 Contributing improvements
- 📢 Sharing with others

---

<div align="center">

### 🔗 Connect with Me

[![Portfolio](https://img.shields.io/badge/Portfolio-000?style=for-the-badge&logo=ko-fi&logoColor=white)](https://www.udemy.com/course/langgraph/?referralCode=FEA50E8CBA24ECD48212)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/eden-marco/)
[![Twitter](https://img.shields.io/badge/Twitter-1DA1F2?style=for-the-badge&logo=twitter&logoColor=white)](https://twitter.com/EdenEmarco177)

**Built with ❤️ by Eden Marco**

</div>
