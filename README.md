# 🚀 Investment Agent

An intelligent AI-powered investment advisor that analyzes companies and provides balanced investment recommendations by evaluating multiple analysis signals using LLMs.

## 📋 Features

- **Multi-Perspective Analysis**: Evaluates companies from 4 different angles:
  - 📈 **Growth Potential** - Company's expansion and innovation capacity
  - 💰 **Financial Strength** - Balance sheet, profitability, and financial metrics
  - 📊 **Market Sentiment** - Current market trends and investor sentiment
  - ⚠️ **Risk Assessment** - Potential risks and market vulnerabilities

- **AI-Powered Recommendations** - Uses LLMs (via Groq) to generate structured investment signals
- **Graph-Based Architecture** - Leverages LangGraph for parallel processing and orchestration
- **Structured Output** - Type-safe signal objects with score and confidence metrics

## 🛠️ Tech Stack

- **LLM Framework**: LangChain & Groq API
- **Graph Orchestration**: LangGraph
- **Data Validation**: Pydantic
- **Environment Management**: Python-dotenv

## 📁 Project Structure

```
Investment_agent/
├── main.py                 # Entry point - Ask investment questions
├── requirements.txt        # Python dependencies
├── .env                   # API keys configuration
├── .gitignore            # Git ignore rules
└── app/
    ├── graph/
    │   └── builder.py          # Graph architecture & workflow
    ├── llm/
    │   └── model.py            # LLM configuration
    ├── nodes/
    │   ├── analyzer_factory.py # Dynamic analyzer node creator
    │   ├── decision.py         # Final recommendation node
    │   ├── positive.py         # Growth potential analyzer
    │   └── __init__.py         # Node exports
    └── schemas/
        ├── signal.py           # Investment signal data model
        ├── state.py            # Agent state definition
        └── __init__.py         # Schema exports
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Groq API Key (free from [console.groq.com](https://console.groq.com))

### Installation

1. **Clone the repository**
   ```bash
   cd Investment_agent
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   source .venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   - Create a `.env` file in the project root:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```

5. **Run the agent**
   ```bash
   python main.py
   ```

## 💡 How It Works

```
1. User Input
   "Should I invest in NVIDIA?"
          ↓
2. Parallel Analysis (Fan-Out)
   ├─→ Growth Potential Analyzer
   ├─→ Financial Strength Analyzer
   ├─→ Market Sentiment Analyzer
   └─→ Risk Assessment Analyzer
          ↓
3. Signal Generation
   Each analyzer returns: {category, score (0-10), confidence (0-1), reasoning}
          ↓
4. Decision Making (Fan-In)
   Senior advisor reviews all signals
          ↓
5. Final Recommendation
   CAUTIOUS / POSITIVE / NEGATIVE approach with reasoning
```

## 📊 Example Output

```
Investment Signal:
- Category: Financial
- Score: 8.5/10
- Confidence: 0.9
- Reasoning: Strong balance sheet, growing revenue...

Final Recommendation:
CAUTIOUS APPROACH - While financial strength is positive, 
market concentration risk should be considered...
```

## 🔧 Configuration

### Changing the LLM Model
Edit `app/llm/model.py`:
```python
def get_llm():
    return ChatGroq(model="llama-3.1-8b-instant", groq_api_key=GROQ_API_KEY)
```

Available Groq models:
- `llama-3.1-8b-instant` (fast, lightweight)
- `mixtral-8x7b-32768` (more capable)
- `llama-3.1-405b-reasoning` (most powerful)

### Customizing Analysis
Edit `app/nodes/__init__.py` to add or modify analyzers:
```python
custom_node = create_analyzer_node(
    category="custom",
    instruction="Your custom analysis instruction"
)
```

## 📝 Adding a New Query

Update `main.py`:
```python
result = graph.invoke({
    "question": "Should I invest in Tesla?",
    "signals": []
})

print(result["final_answer"])
```

## 📦 Dependencies

| Package | Purpose |
|---------|---------|
| `langchain-core` | Core LangChain functionality |
| `langchain-groq` | Groq API integration |
| `langgraph` | Graph-based workflow orchestration |
| `pydantic` | Data validation and type safety |
| `python-dotenv` | Environment variable management |

## 🔐 Security

- Keep your `.env` file private (included in `.gitignore`)
- Never commit API keys to version control
- Use environment variables for all sensitive data

## 🤔 Troubleshooting

### "Invalid API Key" Error
- Verify your GROQ_API_KEY in `.env` is correct
- Check it has proper permissions at console.groq.com

### "Model not found" Error
- The model may be decommissioned
- Update `app/llm/model.py` with a newer model from [Groq's docs](https://console.groq.com/docs/models)

### ModuleNotFoundError
- Ensure virtual environment is activated
- Run `pip install -r requirements.txt`

## 📚 Learn More

- [LangChain Documentation](https://python.langchain.com)
- [LangGraph Guide](https://langchain-ai.github.io/langgraph/)
- [Groq API Docs](https://console.groq.com/docs/api-reference)

## 📄 License

This project is open source and available under the MIT License.

## 💬 Contributing

Contributions welcome! Feel free to:
- Add new analysis nodes
- Improve signal generation
- Enhance the decision-making logic

---

**Happy Investing! 📈**
