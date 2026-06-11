# Stocks Crew

Multi-agent AI system powered by [CrewAI](https://crewai.com) for automated stock research and investment analysis.

## Features

- **Automated Research**: Identifies trending companies from recent news using AI agents
- **Deep Analysis**: Conducts comprehensive financial analysis of identified companies
- **Investment Selection**: Selects optimal investment opportunities based on research
- **Push Notifications**: Sends instant notifications for investment decisions
- **Hierarchical Process**: Orchestrates multi-agent workflows efficiently

## Project Structure

```
stocks/
├── src/stocks/
│   ├── config/
│   │   ├── agents.yaml    # AI agent definitions
│   │   └── tasks.yaml     # Task definitions
│   ├── tools/
│   │   └── push_tool.py   # Custom push notification tool
│   ├── main.py            # Entry point with run/train/replay/test functions
│   ├── crew.py            # Main crew implementation with agents and tasks
│   └── __init__.py
├── output/               # Generated outputs (JSON reports)
└── memory/               # CrewAI memory storage
```

## Prerequisites

- Python >= 3.10, < 3.14
- [UV package manager](https://docs.astral.sh/uv/)
- OpenAI API key

## Installation

1. Install UV:
```bash
pip install uv
```

2. Install project dependencies:
```bash
crewai install
# or
uv sync
```

3. Configure environment variables:
```bash
# Create .env file in project root
OPENAI_API_KEY="your-api-key-here"
TAVILY_API_KEY="your-tavily-api-key"  # Required for search functionality
```

## Usage

### Basic Execution

Run the stock analysis crew:
```bash
crewai run
# or
python src/stocks/main.py
```

This will:
1. Find 2-3 trending companies in the specified sector from recent news
2. Perform detailed financial analysis on each company
3. Select the best investment opportunity
4. Send push notification with recommendation
5. Generate JSON reports in `output/` directory

### Customization

Edit configuration files to customize behavior:

- **Agents**: Modify `src/stocks/config/agents.yaml` to define agent roles, goals, and backstories
- **Tasks**: Edit `src/stocks/config/tasks.yaml` to adjust task descriptions and expected outputs
- **Business Logic**: Customize `src/stocks/crew.py` for additional tools or logic
- **Inputs**: Change sector in `src/stocks/main.py` (line 21)

### Advanced Options

- **Training**: Train the crew for better performance:
  ```bash
  python src/stocks/main.py train <iterations> <filename>
  ```

- **Replay**: Replay previous crew execution:
  ```bash
  python src/stocks/main.py replay <task_id>
  ```

- **Test**: Test crew execution:
  ```bash
  python src/stocks/main.py test <iterations> <eval_llm>
  ```

- **Trigger**: Run with custom payload:
  ```bash
  python src/stocks/main.py run_with_trigger '{"topic": "AI", "sector": "Technology"}'
  ```

## AI Agents

The system uses four specialized AI agents:

1. **Buscador de tendencias** - Identifies trending companies from recent news
2. **Investigador financiero** - Conducts detailed financial analysis
3. **Selector de acciones** - Selects optimal investment opportunities
4. **Gerente** - Coordinates agent workflows in hierarchical process

## Output

The crew generates JSON outputs in the `output/` directory:

- `output/tendencias.json` - List of trending companies
- `output/reporte.json` - Detailed research reports
- `output/decision.json` - Investment selection decision

## Configuration

### Required Environment Variables

- `OPENAI_API_KEY` - OpenAI API key for LLM access
- `TAVILY_API_KEY` - Tavily API key for web search (optional)

### Custom Search Engine

Replace TavilySearchTool in `src/stocks/crew.py` with alternative search tools like:

- [GoogleSearchTool](https://docs.crewai.com/tools/google-search-tool)
- [SerperDevTool](https://docs.crewai.com/tools/serper-dev-tool)

## Documentation

- [CrewAI Documentation](https://docs.crewai.com)
- [OpenAI API Documentation](https://platform.openai.com/docs)
- [Tavily API Documentation](https://tavily.com)

## License

[Specify your license here]

## Contributing

[Add contribution guidelines here]
