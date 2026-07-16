\# AI Text Summarizer



An AI-powered text summarization application built using Python and Google's Gemini API. The application generates concise summaries from user-provided text and supports multiple summarization styles through prompt engineering.



\## Features



\- Summarize long text using Google Gemini

\- Multiple summary styles:

&#x20; - Short Summary

&#x20; - Bullet Point Summary

&#x20; - Detailed Summary

\- Prompt templates for reusable prompts

\- Environment variable support using `.env`

\- Modular project structure

\- Input validation

\- Exception handling



\## Tech Stack



\- Python 3

\- Google Gemini API

\- google-genai SDK

\- python-dotenv



\## Project Structure



```

ai-text-summarizer/

│

├── app/

│   ├── \_\_init\_\_.py

│   ├── config.py

│   ├── prompts.py

│   ├── summarizer.py

│   └── main.py

│

├── .env

├── .gitignore

├── README.md

├── requirements.txt

└── venv/

```



\## Installation



Clone the repository:



```bash

git clone <repository-url>

cd ai-text-summarizer

```



Create a virtual environment:



```bash

python -m venv venv

```



Activate the environment.



Install dependencies:



```bash

pip install -r requirements.txt

```



Create a `.env` file:



```env

GEMINI\_API\_KEY=YOUR\_API\_KEY

```



Run the project:



```bash

python -m app.main

```



\## Sample Output



```

Choose Summary Type

1\. Short

2\. Bullet

3\. Detailed



Enter Text:

Artificial Intelligence is transforming software engineering...



Summary:

• AI improves developer productivity.

• Automates repetitive tasks.

• Enables intelligent applications.

```



\## Concepts Learned



\- Google Gemini API Integration

\- Prompt Engineering

\- Environment Variables

\- Python Modules

\- Error Handling

\- Input Validation

\- Modular Application Design



\## Future Improvements



\- Web Interface using FastAPI

\- PDF Summarization

\- File Upload Support

\- Streaming Responses

\- Export Summary to PDF

