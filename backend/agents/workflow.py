from typing import TypedDict

from langgraph.graph import END, START, StateGraph
from openai import OpenAI

from algorithms.binary_search import binary_search_contains
from algorithms.string_matching import brute_force_search, kmp_search
from core.config import settings

RISK_WORDS = {"penalty": "High", "fine": "High", "liability": "Medium", "termination": "Medium"}


class AgentState(TypedDict):
    clauses: list[dict]
    summary: str
    risk_score: float
    recommendations: list[str]


class AgentOrchestrator:
    def __init__(self):
        self.client = OpenAI(api_key=settings.openai_api_key) if settings.openai_api_key else None
        graph = StateGraph(AgentState)
        graph.add_node("llm_agent", self.llm_agent)
        graph.add_node("risk_agent", self.risk_agent)
        graph.add_node("search_agent", self.search_agent)
        graph.add_node("recommendation_agent", self.recommendation_agent)
        graph.add_edge(START, "llm_agent")
        graph.add_edge("llm_agent", "risk_agent")
        graph.add_edge("risk_agent", "search_agent")
        graph.add_edge("search_agent", "recommendation_agent")
        graph.add_edge("recommendation_agent", END)
        self.graph = graph.compile()

    def llm_agent(self, state: AgentState) -> AgentState:
        text = "\n".join(c["text"] for c in state["clauses"][:15])
        if self.client:
            resp = self.client.responses.create(
                model="gpt-4.1-mini",
                input=[{"role": "user", "content": f"Summarize this legal document briefly:\n{text}"}],
            )
            summary = resp.output_text
        else:
            summary = "Local summary: document analyzed without external LLM key."
        state["summary"] = summary
        return state

    def risk_agent(self, state: AgentState) -> AgentState:
        total = 0.0
        for clause in state["clauses"]:
            clause_text = clause["text"].lower()
            score = 0.1
            level = "Low"
            for word, lvl in RISK_WORDS.items():
                if kmp_search(clause_text, word):
                    score += 0.35 if lvl == "High" else 0.2
                    level = "High" if lvl == "High" else level
            clause["risk_score"] = min(score, 1.0)
            clause["risk_level"] = "Medium" if 0.35 <= score < 0.7 else ("High" if score >= 0.7 else "Low")
            total += clause["risk_score"]
        state["risk_score"] = round(total / max(len(state["clauses"]), 1), 3)
        return state

    def search_agent(self, state: AgentState) -> AgentState:
        sorted_keywords = sorted(list(RISK_WORDS.keys()))
        for clause in state["clauses"]:
            text = clause["text"].lower()
            for keyword in sorted_keywords:
                if binary_search_contains(sorted_keywords, keyword) != -1 and brute_force_search(text, keyword):
                    clause["importance_score"] += 0.3
        return state

    def recommendation_agent(self, state: AgentState) -> AgentState:
        recs = []
        for c in state["clauses"]:
            if c["risk_level"] == "High":
                recs.append(f"Section {c['section_index']}: risky clause detected. Review immediately.")
        if not recs:
            recs.append("No high-risk clauses found, but legal review is still recommended.")
        state["recommendations"] = recs
        return state

    def run(self, clauses: list[dict]) -> AgentState:
        return self.graph.invoke(
            {"clauses": clauses, "summary": "", "risk_score": 0.0, "recommendations": []}
        )
