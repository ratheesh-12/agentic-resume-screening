# Agentic Resume Screening System

An intelligent resume screening system powered by Google Gemini AI that evaluates candidates against job descriptions using multi-agent architecture.

## Features

- **AI-Powered Analysis**: Uses Google Gemini 2.0 Flash for intelligent resume extraction and evaluation
- **Multi-Agent System**: Separate agents for resume extraction, job description parsing, and candidate evaluation
- **Modern Tech Stack**: FastAPI backend + React TypeScript frontend
- **CORS Enabled**: Ready for cross-origin requests

## Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8+** (for backend)
- **Node.js 18+** and **npm** (for frontend)
- **Google Gemini API Key** (get it from [Google AI Studio](https://makersuite.google.com/app/apikey))

## Installation Guide

### Backend Setup

1. **Navigate to the Backend directory**
   ```bash
   cd Backend
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python3 -m venv venv
   ```

3. **Activate the virtual environment**
   - On Linux/Mac:
     ```bash
     source venv/bin/activate
     ```
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```

4. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure environment variables**
   
   Create a `.env` file in the `Backend` directory:
   ```bash
   touch .env
   ```
   
   Add your Google Gemini API key:
   ```
   GOOGLE_API_KEY=your_gemini_api_key_here
   ```

6. **Start the backend server**
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```
   
   The API will be available at `http://localhost:8000`
   
   View API documentation at `http://localhost:8000/docs`

### Frontend Setup

1. **Navigate to the Frontend directory**
   ```bash
   cd Frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Start the development server**
   ```bash
   npm run dev
   ```
   
   The frontend will be available at `http://localhost:3001`

## Quick Start (Alternative)

You can use the provided startup script:

```bash
chmod +x start.sh
./start.sh
```

This will start both backend and frontend simultaneously.

## Project Structure

```
agentic-resume-screening/
├── Backend/
│   ├── app/
│   │   ├── main.py              # FastAPI application
│   │   ├── prompts.py           # AI prompts
│   │   ├── parsepdf.py          # PDF parser
│   │   ├── gemini_client.py     # Gemini API client
│   │   ├── resume_screener.py   # Main screening logic
│   │   └── agents/              # Agent implementations
│   │       ├── resume_extractor_agent.py
│   │       ├── jd_extractor_agent.py
│   │       └── candidate_evaluation_agent.py
│   ├── requirements.txt
│   └── .env                     # API keys (create this)
├── Frontend/
│   ├── src/
│   │   ├── App.tsx             # Main React component
│   │   ├── api.ts              # API client
│   │   └── types.ts            # TypeScript types
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

## Usage

1. **Start both servers** (backend on port 8000, frontend on port 3001)

2. **Open the frontend** at `http://localhost:3001`

3. **Upload a resume** in PDF format

4. **Enter job description** details

5. **Click "Screen Resume"** to get AI-powered evaluation

6. **View results** including:
   - Candidate information extraction
   - Skills matching analysis
   - Overall fit score
   - Detailed recommendations

## API Endpoints

### `POST /screening/`

Screen a resume against a job description.

**Request:**
- `resume`: PDF file (multipart/form-data)
- `job_description`: JSON string with job details

**Response:**
```json
{
  "status": "success",
  "data": {
    "resume_data": { ... },
    "job_description": { ... },
    "evaluation": { ... }
  }
}
```

## Environment Variables

### Backend (.env)

```
GOOGLE_API_KEY=your_google_gemini_api_key
```

## Troubleshooting

### Backend Issues

**Port already in use:**
```bash
# Change the port
uvicorn app.main:app --reload --port 8001
```

**Virtual environment activation fails:**
```bash
# Recreate the virtual environment
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

**Missing GOOGLE_API_KEY:**
- Ensure `.env` file exists in Backend directory
- Verify the API key is correct
- Restart the backend server after adding the key

### Frontend Issues

**Port 3001 already in use:**
```bash
# Vite will automatically try the next available port
# Or specify a different port in vite.config.ts
```

**Dependencies installation fails:**
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install
```

**CORS errors:**
- Ensure backend is running on port 8000
- Check that CORS is properly configured in `Backend/app/main.py`

## Technology Stack

### Backend
- **FastAPI**: Modern Python web framework
- **Google Gemini 2.0 Flash**: AI model for text analysis
- **PyPDF2**: PDF parsing
- **Uvicorn**: ASGI server
- **Python-dotenv**: Environment variable management

### Frontend
- **React 18**: UI library
- **TypeScript**: Type-safe JavaScript
- **Vite**: Build tool and dev server
- **Tailwind CSS**: Utility-first CSS framework
- **Axios**: HTTP client

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License.

## Support

For issues and questions, please open an issue on GitHub.
