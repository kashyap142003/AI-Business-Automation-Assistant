# AI Business Automation Assistant

An AI-powered assistant that automates repetitive business tasks like email drafting, meeting summaries, and proposal generation using structured prompts and workflows.

## Features

- 📧 **Email Generator** - Draft professional emails with customizable purpose, tone, and key points
- 📝 **Meeting Notes** - Summarize meeting notes with key decisions and action items
- 📄 **Proposal Generator** - Create business proposals with structured sections

## Tech Stack

- **Streamlit** - Web interface
- **LangChain** - LLM orchestration framework
- **OpenAI API** - Language model (via OpenRouter)

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/ai-business-automation-assistant.git
   cd ai-business-automation-assistant
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create `config.py` file in the root directory:
   ```python
   OPENAI_API_KEY = "your-api-key-here"
   ```

4. Run the application:
   ```bash
   streamlit run main_app.py
   ```

## Project Structure

```
AI Business Automation Assistant/
├── main_app.py          # Main landing page
├── pages/               # Streamlit multipage app pages
│   ├── email_generator.py
│   ├── notes_generator.py
│   └── proposal_generator.py
├── prompts.py           # Prompt templates
├── config.py            # API configuration (not in repo)
└── requirements.txt     # Python dependencies
```

## Usage

1. Run the app and navigate to the sidebar
2. Choose a tool (Email Generator, Meeting Notes, or Proposal Generator)
3. Fill in the required fields
4. Click the generate button
5. View and copy the generated content

## License

MIT License
