# Job Application Automation System

An intelligent job application automation system that scrapes tech jobs, matches them to your skills, and automates the application process using AI.

## Features

- **Automated Job Scraping**: Daily scraping from multiple tech job boards
- **Smart Job Matching**: AI-powered matching based on skills, preferences, and location
- **Automated Applications**: Intelligent form filling with AI assistance
- **Cover Letter Generation**: AI-generated cover letters based on company research
- **Captcha Handling**: Built-in captcha solving for robust scraping
- **Modern Web Interface**: React-based frontend for job management

## Architecture

- **Backend**: FastAPI Python server
- **Frontend**: React with TypeScript
- **Database**: SQLite with SQLAlchemy ORM
- **AI**: OpenAI integration for cover letters and form interpretation
- **Scraping**: Selenium + BeautifulSoup with captcha handling

## Setup

1. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your OpenAI API key and other settings
   ```

3. Run the backend:
   ```bash
   python main.py
   ```

4. Run the frontend:
   ```bash
   cd frontend
   npm install
   npm start
   ```

## Usage

1. Configure your skills, preferences, and resume in the web interface
2. The system will automatically scrape jobs daily
3. Review matched jobs in the dashboard
4. Click "Apply" to start the automated application process
5. Review and confirm AI-generated cover letters
6. Monitor application status

## Security Notes

- Never commit API keys or sensitive information
- Use environment variables for configuration
- Implement proper authentication for production use
