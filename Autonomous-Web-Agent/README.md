# Autonomous Web Agent

## Project Overview
An intelligent web navigator built using the `browser-use` library and GPT-4o. It autonomously handles complex, multi-page workflows such as form submissions and portal navigation based on structured user profiles.

## The Strategy
Traditional RPA is rigid; LLM-powered agents are adaptive. The strategy for this project demonstrates:
- **Semantic UI Understanding**: Navigating websites by "understanding" the purpose of elements rather than relying on brittle CSS selectors.
- **Dynamic Task Orchestration**: Breaking down complex goals (e.g., job application) into logical, verifiable steps.
- **Data-Driven Automation**: Using structured JSON profiles as the "source of truth" for automated interactions.

## Technical Highlights
- **LLM-Guided Navigation**: Orchestrates a browser session using state-of-the-art vision and text models.
- **Custom Tool Integration**: Features a specialized file upload tool extension for the agent.
- **Robust Error Handling**: Step-by-step verification logic to ensure task completion.

## Usage
```bash
python src/autonomous_job_navigator.py --url https://example-portal.com --config configs/demo_profile.json
```

## Setup
1. Configure `OPENAI_API_KEY` and other credentials in `.env`.
2. Ensure Playwright/Browser-use dependencies are installed.
