from langgraph.graph import StateGraph, END
from council_agents.nidhi_agent import finance_agent
from council_agents.hades import hades_agent
from council_agents.karan_agent import sales_agent
from council_agents.shlok_agent import ops_model

def build_graph():
    graph = StateGraph(dict)

    graph.add_node("sales", sales_agent)
    graph.add_node("ops", ops_model)
    graph.add_node("finance", finance_agent)
    graph.add_node("final_decision", hades_agent)

    graph.set_entry_point("sales")
    graph.add_edge("sales", "ops")
    graph.add_edge("ops", "finance")
    graph.add_edge("finance", "final_decision")
    graph.add_edge("final_decision", END)

    return graph.compile()
