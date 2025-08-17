# Job Application Automation System - Setup Guide

This guide will walk you through setting up and running the Job Application Automation System on your local machine.

## Prerequisites

Before you begin, make sure you have the following installed:

- **Python 3.8+** - [Download Python](https://www.python.org/downloads/)
- **Node.js 16+** - [Download Node.js](https://nodejs.org/)
- **npm** - Usually comes with Node.js
- **Git** - [Download Git](https://git-scm.com/)

## Quick Start (Recommended)

1. **Clone the repository** (if you haven't already):
   ```bash
   git clone <repository-url>
   cd job-applier
   ```

2. **Run the startup script**:
   ```bash
   ./start.sh
   ```

   This script will:
   - Check your dependencies
   - Create a Python virtual environment
   - Install all required packages
   - Set up your environment file
   - Start both backend and frontend services

3. **Configure your environment**:
   - The script will create a `.env` file from `.env.example`
   - Edit the `.env` file with your API keys and preferences
   - Save the file and press Enter to continue

4. **Access the application**:
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## Manual Setup

If you prefer to set up manually or encounter issues with the startup script:

### Backend Setup

1. **Create and activate Python virtual environment**:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env file with your configuration
   ```

4. **Start the backend**:
   ```bash
   python main.py
   ```

### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install Node.js dependencies**:
   ```bash
   npm install
   ```

3. **Start the frontend**:
   ```bash
   npm start
   ```

## Environment Configuration

The `.env` file contains important configuration settings:

### Required Settings

- **`OPENAI_API_KEY`**: Your OpenAI API key for AI features
- **`DATABASE_URL`**: Database connection string (default: SQLite)

### Optional Settings

- **`SCRAPING_INTERVAL_HOURS`**: How often to scrape jobs (default: 24)
- **`MAX_JOBS_PER_SCRAPE`**: Maximum jobs to scrape per session (default: 100)
- **`JOB_BOARDS`**: Comma-separated list of job boards to scrape
- **`DEFAULT_LOCATION`**: Default location for job searches
- **`CAPTCHA_SOLVER_API_KEY`**: API key for captcha solving service

### Example .env file:
```env
OPENAI_API_KEY=your_openai_api_key_here
DATABASE_URL=sqlite:///./job_applier.db
SCRAPING_INTERVAL_HOURS=24
MAX_JOBS_PER_SCRAPE=100
JOB_BOARDS=indeed,linkedin,glassdoor
DEFAULT_LOCATION=San Francisco, CA
DEFAULT_REMOTE_PREFERENCE=true
CAPTCHA_SOLVER_API_KEY=your_captcha_solver_key
HOST=0.0.0.0
PORT=8000
DEBUG=true
```

## API Keys Setup

### OpenAI API Key

1. Go to [OpenAI Platform](https://platform.openai.com/)
2. Sign up or log in to your account
3. Navigate to API Keys section
4. Create a new API key
5. Copy the key and paste it in your `.env` file

### Captcha Solver API Key (Optional)

For automated captcha solving:

1. **2captcha**: [Sign up here](https://2captcha.com/)
2. **AntiCaptcha**: [Sign up here](https://anti-captcha.com/)
3. Add your API key to the `.env` file

## Database Setup

The application uses SQLite by default, which requires no additional setup. The database file will be created automatically when you first run the application.

If you want to use a different database:

1. **PostgreSQL**:
   ```env
   DATABASE_URL=postgresql://user:password@localhost/job_applier
   ```

2. **MySQL**:
   ```env
   DATABASE_URL=mysql://user:password@localhost/job_applier
   ```

## Troubleshooting

### Common Issues

#### Backend won't start
- Check if port 8000 is available
- Verify your `.env` file is properly configured
- Check Python virtual environment is activated
- Look for error messages in the terminal

#### Frontend won't start
- Check if port 3000 is available
- Verify Node.js version is 16+
- Try deleting `node_modules` and running `npm install` again
- Check for error messages in the terminal

#### Database errors
- Ensure the database URL is correct
- Check database permissions
- For SQLite, ensure the directory is writable

#### API errors
- Verify your OpenAI API key is correct
- Check if you have sufficient API credits
- Ensure the backend is running and accessible

#### Scraping issues
- Check your internet connection
- Verify job board URLs are accessible
- Some job boards may block automated access
- Consider using a proxy or VPN if needed

### Performance Optimization

1. **Database**: Use PostgreSQL for production deployments
2. **Caching**: Enable Redis for better performance
3. **Scraping**: Adjust scraping intervals based on your needs
4. **API Limits**: Monitor OpenAI API usage and costs

## Development Setup

For developers who want to contribute:

1. **Install development dependencies**:
   ```bash
   pip install -r requirements-dev.txt  # If available
   ```

2. **Set up pre-commit hooks**:
   ```bash
   pre-commit install
   ```

3. **Run tests**:
   ```bash
   pytest
   ```

4. **Code formatting**:
   ```bash
   black .
   isort .
   ```

## Production Deployment

For production use:

1. **Use a production WSGI server** (e.g., Gunicorn)
2. **Set up a reverse proxy** (e.g., Nginx)
3. **Use environment variables** for all sensitive data
4. **Enable HTTPS** with proper SSL certificates
5. **Set up monitoring and logging**
6. **Use a production database** (PostgreSQL recommended)
7. **Implement proper authentication and authorization**

## Support

If you encounter issues:

1. Check the troubleshooting section above
2. Review the application logs
3. Check the [Issues](https://github.com/your-repo/issues) page
4. Create a new issue with detailed information

## License

This project is licensed under the MIT License - see the LICENSE file for details.
