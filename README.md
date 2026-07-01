# AI Agent 🤖

An AI coding agent built with Python and Google's Gemini API.

This project demonstrates how to build an agent that can understand user requests, decide which tools to use, execute functions safely, and provide a final response.

The agent can inspect files, read and modify code, and run Python programs inside a controlled working directory.

---

## ✨ Features

- 💬 Natural language interaction with Gemini AI
- 🧠 Agent loop for multi-step problem solving
- 🛠️ Function calling support
- 📂 List files and directories
- 📖 Read file contents safely
- ✍️ Write and update files
- ▶️ Execute Python files
- 🔒 Working directory security restrictions
- 📊 Optional verbose mode for debugging

---

## 🏗️ Project Structure


Ai_Agent/
│
├── main.py # Main agent entry point
├── prompts.py # System prompt configuration
├── call_function.py # Function declarations and execution handler
├── config.py # Project configuration
│
├── functions/
│ ├── get_files_info.py # List directory contents
│ ├── get_file_content.py # Read files
│ ├── write_file.py # Write files
│ └── run_python_file.py # Execute Python scripts
│
├── calculator/
│ ├── main.py
│ └── pkg/
│ ├── calculator.py
│ └── render.py
│
└── tests/


---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone <repository-url>
cd Ai_Agent
2. Install dependencies

This project uses uv for dependency management.

uv sync
3. Configure Gemini API

Create a .env file in the project root:

GEMINI_API_KEY=your_api_key_here

Get your API key from Google AI Studio:

https://aistudio.google.com/

▶️ Running the Agent

Run the agent with a prompt:

uv run main.py "your request here"

Example:

uv run main.py "list the files in the project"
🐞 Verbose Mode

Enable detailed output:

uv run main.py "read calculator.py" --verbose

Example output:

Calling function: get_file_content({'file_path':'calculator.py'})

-> file contents...

Final response:
The file contains...
🛠️ Available Agent Tools
Get Files Info

Allows the agent to inspect directories.

Example:

List files in the pkg directory
Read File Content

Allows the agent to analyze source code.

Example:

Read calculator.py
Write File

Allows the agent to modify files.

Example:

Create a new file named test.py
Run Python File

Allows the agent to execute Python scripts.

Example:

Run tests.py
🔐 Security

The agent only works inside the configured working directory.

It prevents:

Accessing files outside the project
Reading unauthorized system files
Writing outside the allowed directory
🧪 Testing

Run project tests:

uv run test_get_files_info.py
uv run test_get_file_content.py
uv run test_write_file.py
uv run test_run_python_file.py
🧰 Technologies
Python
Google Gemini API
Google GenAI SDK
uv
argparse
dotenv
📚 Learning Goals

This project explores:

Large Language Model agents
Tool/function calling
Prompt engineering
Agent loops
Secure file operations
AI-assisted coding workflows
👩‍💻 Author

Aprar Ismail

Software Engineering Student
