

from langgraph.graph import START, MessagesState, StateGraph

from agent.node.extend import extend_node

extend_graph = (
    StateGraph(MessagesState)
    .add_node(extend_node)
    .add_edge(START , "extend_node")
    .compile()
)