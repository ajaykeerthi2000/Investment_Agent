from app.graph.builder import build_graph


graph = build_graph()

result = graph.invoke({
    "question": "Should I invest in NVIDIA?",
    "signals": []
})

print(result["final_answer"])
