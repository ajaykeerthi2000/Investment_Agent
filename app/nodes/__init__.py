from app.nodes.analyzer_factory import create_analyzer_node


positive_node = create_analyzer_node(
    category="positive",
    instruction="Evaluate the company's growth potential."
)

financial_node = create_analyzer_node(
    category="financial",
    instruction="Evaluate the company's financial strength."
)

sentiment_node = create_analyzer_node(
    category="sentiment",
    instruction="Evaluate current market sentiment toward the company."
)

risk_node = create_analyzer_node(
    category="risk",
    instruction="Evaluate the investment risks."
)
