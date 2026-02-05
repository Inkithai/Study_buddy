# Study Buddy

A FastAPI web application that analyzes syllabi and provides study materials with AI-powered topic extraction and YouTube playlist integration.

## Quick Start

1. **Get API Key**
   - Visit [OpenRouter.ai](https://openrouter.ai) and get your API key
   - Create `.env` file with: `OPENROUTER_API_KEY=your_key_here`

2. **Install Dependencies**
   ```bash
   python -m pip install -r requirements.txt
   ```

3. **Install Tesseract OCR** (Required for image processing)
   - **Windows:** Download from [GitHub Release](https://github.com/UB-Mannheim/tesseract/wiki) or install via Chocolatey: `choco install tesseract`
   - **macOS:** Install via Homebrew: `brew install tesseract`
   - **Linux:** Install via package manager: `sudo apt-get install tesseract-ocr`

4. **Run Application**
   ```bash
   python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

5. **Access**
   - Open browser: `http://localhost:8000`

## Features

- 📝 Text analysis for syllabus content
- 📄 PDF syllabus processing (up to 50MB)
- 📷 Image text extraction (OCR)
- 🎥 Automatic YouTube playlist suggestions
- 🤖 AI-powered topic categorization
- 📱 Fully responsive design (all device sizes)
- 🌙 Dark/light mode toggle
- 📤 PDF export functionality
- ♿ Accessibility optimized (screen reader support)
- 📱 PWA support (installable on mobile devices)
- 🖨️ Print-friendly layout

## API Endpoints

- `POST /analyze-text` - Analyze text content
- `POST /analyze-pdf` - Analyze PDF files  
- `POST /analyze-image` - Analyze images with text
- `GET /` - Web interface

## Responsive Design

The application features a fully responsive design that works seamlessly across all devices:

- **Desktop (1024px+)**: Side-by-side layout with fixed left panel
- **Tablet (768px-1024px)**: Adjusted proportions and spacing
- **Mobile (480px-768px)**: Stacked layout with optimized controls
- **Small Mobile (<480px)**: Compact design with touch-friendly elements
- **Landscape Mobile**: Adaptive row layout for better space utilization
- **Ultra-wide (1800px+)**: Centered layout with optimized spacing
- **High DPI displays**: Crisp rendering and sharp visuals
- **Print-friendly**: Clean layout for printing results

## Requirements

- Python 3.8+
- OpenRouter API key
- Dependencies listed in `requirements.txt`


netstat -ano | findstr :8000
taskkill /f /pid 8052
