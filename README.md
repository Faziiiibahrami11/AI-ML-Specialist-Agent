# AI & ML Specialist Agent

A Local AI Assistant specialized in Artificial Intelligence and Machine Learning, built with Python and powered by Qwen2.5 1.5B through Ollama.

## Features

- **Local AI Interaction:** Chat with a locally running Qwen2.5 model.
- **Conversation Memory:** Save and load conversation history.
- **Dataset Analysis:** Analyze CSV datasets using Pandas.
- **AI-Powered Insights:** Generate natural-language interpretations of dataset reports.
- **Error Handling:** Handle missing files and execution errors.

## Technologies Used

- Python
- Ollama
- Qwen2.5 1.5B
- Pandas
- JSON

## Project Structure

```text
AI-ML-Specialist-Agent/
│
├── agent.py
├── local_ai.py
├── memory.py
├── dataset_analyzer.py
├── students.csv
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/Faziiiibahrami11/AI-ML-Specialist-Agent.git
```

2. Navigate to the project directory:

```bash
cd AI-ML-Specialist-Agent
```

3. Create and activate a virtual environment:

```bash
python -m venv .venv
```

4. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

5. Make sure Ollama is installed and the Qwen2.5 1.5B model is available:

```bash
ollama pull qwen2.5:1.5b
```

6. Run the agent:

```bash
python agent.py
```

## Dataset Analysis

To analyze a CSV dataset, use:

```text
/analyze students.csv
```

The agent generates a dataset report and provides an AI-powered interpretation.

## Project Status

Developed as a practical Python project exploring local AI assistants, conversation memory, and dataset analysis.

## Author

Faezeh Bahrami rad
