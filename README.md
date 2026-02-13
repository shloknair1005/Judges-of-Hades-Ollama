# Judges of Hades 🔱

A modern Decision Support System (DSS) powered by multi-agent architecture and local LLMs via Ollama. Named after the three judges of the Greek underworld (Minos, Rhadamanthus, and Aeacus), this system employs multiple AI agents to collaboratively analyze, deliberate, and provide well-reasoned decisions.

## 🌟 Overview

Judges of Hades is an intelligent decision-making framework that leverages the power of multiple AI agents working in council to evaluate complex problems and provide balanced, multi-perspective recommendations. By running locally with Ollama, it ensures privacy and control over your decision-making process.

## ✨ Key Features

- **Multi-Agent Council**: Multiple specialized AI agents collaborate to provide diverse perspectives
- **Local LLM Integration**: Powered by Ollama for complete privacy and offline capability
- **Graph-Based Workflow**: Structured decision-making process using state graphs
- **Memory System**: Maintains context and conversation history for coherent deliberations
- **Evaluation Framework**: Built-in evaluation mechanisms to assess decision quality
- **Web Interface**: User-friendly Flask-based frontend for easy interaction
- **Configurable Architecture**: Flexible configuration system for customizing agent behavior

## 🏗️ Architecture

The project follows a modular architecture:

```
Judges-of-Hades-Ollama/
├── council_agents/      # Agent definitions and behaviors
├── evaluation/          # Decision evaluation and scoring mechanisms
├── llms/               # LLM integration and management
├── memory/             # Conversation and context management
├── static/             # Web UI assets (CSS, JS, images)
├── app.py             # Flask web application
├── graph.py           # State graph workflow definition
├── config.py          # Configuration management
├── schemas.py         # Data schemas and models
└── requirements.txt   # Python dependencies
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- [Ollama](https://ollama.ai/) installed and running
- Git

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/shloknair1005/Judges-of-Hades-Ollama.git
cd Judges-of-Hades-Ollama
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up Ollama**
```bash
# Pull a recommended model (e.g., llama2, mistral, or your preferred model)
ollama pull llama2
```

4. **Configure the system**
   
   Edit `config.py` to customize:
   - Model selection
   - Agent personalities and roles
   - System parameters

5. **Run the application**
```bash
python app.py
```

6. **Access the web interface**
   
   Open your browser and navigate to `http://localhost:5000` (or the configured port)

## 💡 Usage

### Basic Workflow

1. **Present Your Decision**: Enter the problem or decision you need help with
2. **Council Deliberation**: The AI agents will discuss and analyze from different perspectives
3. **Review Recommendations**: Examine the collective wisdom and individual viewpoints
4. **Make Informed Choice**: Use the insights to guide your final decision

### Example Use Cases

- **Business Decisions**: Strategic planning, resource allocation, risk assessment
- **Technical Architecture**: Technology stack selection, system design choices
- **Personal Decisions**: Career moves, major purchases, life planning
- **Problem Analysis**: Complex problem decomposition and solution exploration

## 🤖 Agent Council

The system employs multiple agents, each with specialized roles:

- **Analytical Judge**: Focuses on logical reasoning and data-driven insights
- **Ethical Judge**: Considers moral implications and stakeholder impact
- **Practical Judge**: Evaluates feasibility and real-world constraints
- **Creative Judge**: Explores innovative solutions and alternative perspectives

(Note: Actual agent roles may vary based on configuration)

## 🔧 Configuration

### Model Selection

In `config.py`, you can specify which Ollama model to use:

```python
MODEL_NAME = "llama2"  # or "mistral", "codellama", etc.
```

### Agent Customization

Customize agent personalities, system prompts, and behavior in the `council_agents/` directory.

### Memory Settings

Configure context window size and memory retention in `memory/` settings.

## 📊 Evaluation

The evaluation system assesses:
- Decision quality and completeness
- Argument strength and coherence
- Diversity of perspectives
- Practical applicability

## 🛠️ Development

### Project Structure Details

- **app.py**: Flask application entry point and route definitions
- **graph.py**: Defines the state machine and agent interaction workflow
- **schemas.py**: Pydantic models for data validation and structure
- **config.py**: Centralized configuration management
- **council_agents/**: Agent implementations and prompts
- **evaluation/**: Metrics and evaluation logic
- **llms/**: Ollama integration and LLM utilities
- **memory/**: Conversation history and state management
- **static/**: Frontend assets (HTML, CSS, JavaScript)

### Adding Custom Agents

1. Create a new agent definition in `council_agents/`
2. Define agent personality and expertise
3. Register the agent in `graph.py`
4. Update configuration if needed

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues, fork the repository, and create pull requests for:

- New agent types or personalities
- Enhanced evaluation metrics
- UI/UX improvements
- Documentation improvements
- Bug fixes

## 📝 License

This project's license is not specified. Please check with the repository owner or add an appropriate license file.

## 🙏 Acknowledgments

- Inspired by the three judges of Hades in Greek mythology: Minos, Rhadamanthus, and Aeacus
- Powered by [Ollama](https://ollama.ai/) for local LLM inference
- Built with Flask for the web interface

## 📧 Contact

For questions, suggestions, or collaboration:
- GitHub: [@shloknair1005](https://github.com/shloknair1005)
- Repository: [Judges-of-Hades-Ollama](https://github.com/shloknair1005/Judges-of-Hades-Ollama)

## 🔮 Future Enhancements

- [ ] Support for multiple LLM backends (OpenAI, Anthropic, etc.)
- [ ] Enhanced visualization of agent deliberations
- [ ] Export decisions as reports (PDF, Markdown)
- [ ] Integration with external data sources
- [ ] Multi-language support
- [ ] API endpoints for programmatic access
- [ ] Docker containerization
- [ ] Advanced analytics dashboard

---

**Note**: This is a Decision Support System designed to assist human decision-making, not replace it. Always apply critical thinking and domain expertise when making important decisions.
