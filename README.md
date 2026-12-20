LLM Engineering Projects

A collection of hands-on AI and LLM engineering projects built with the OpenAI API, local open-source models (Ollama), RAG, QLoRA fine-tuning, and autonomous agents.

Projects


1. Automated Company Brochure Generator (company-brochure-generator/)

An end-to-end LLM pipeline that takes a company name and primary URL, scrapes the website, identifies key subpages using structured JSON outputs, and streams a tailored Markdown brochure for prospective clients, investors, and recruits.

Architecture & Key Features

• Single-Pass Web Scraper (Website in scraper.py): Fetches and parses HTML once using requests and BeautifulSoup, extracting clean body text and hyperlinks without redundant network calls.
• Structured Link Filtering (RelevantLinks): Uses one-shot prompting and OpenAI's JSON mode (response_format={"type": "json_object"}) to filter out navigation noise, classify high-value pages (About, Careers, Product), and resolve relative links into full HTTPS URLs.
• Multi-Page Context & Real-Time Streaming (BrochureGenerator): Aggregates content across selected subpages and streams the final formatted Markdown brochure live.

Tech Stack

• Language: Python
• Libraries: openai, beautifulsoup4, requests, python-dotenv

Setup & Usage

1. Clone the repository:bash
git clone https://github.com
cd llm-engineering-projects
Use code with caution.
2. Configure your API key:
Create a .env file in the project directory and add your OpenAI key:env
OPENAI_API_KEY=your_api_key_here
Use code with caution.
3. Run the notebook:
Open company-brochure-generator/company_brochure_generator.ipynb in Jupyter or Cursor and execute the cells.
