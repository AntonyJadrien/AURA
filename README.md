# AURA - Automated Rockfall Risk Analytics for Open-Pit Mines

A full-stack web platform for automated rockfall risk visualization and alerting in open-pit mining operations. The system enables mine invigilators to upload geotechnical data, DEM images, and drone imagery to analyze Factor of Safety (FS) values and receive real-time SMS alerts for critical conditions.

## 🏗️ Architecture

- **Backend**: Python/FastAPI with Pandas for data processing and Twilio for SMS alerts
- **Frontend**: React/Next.js with TypeScript and Tailwind CSS
- **Data Processing**: CSV analysis using Pandas for Factor of Safety extraction
- **Notifications**: SMS alerts via Twilio API for critical conditions (FS < 1)

## 📋 Prerequisites

### Backend Requirements
- Python 3.9 or higher
- pip (Python package manager)

### Frontend Requirements
- Node.js 18 or higher
- npm or yarn package manager

### External Services
- Twilio account for SMS alerts (optional but recommended)

## 🚀 Quick Start

### 1. Clone and Setup

```bash
git clone <repository-url>
cd aura-rockfall-analytics
```

### 2. Backend Setup

```bash
cd backend

# Copy environment template
cp .env.example .env

# Edit .env file with your Twilio credentials
# TWILIO_ACCOUNT_SID=your_account_sid
# TWILIO_AUTH_TOKEN=your_auth_token  
# TWILIO_PHONE_NUMBER=your_twilio_phone

# Install dependencies and start server
python start_dev.py
# OR use shell script: ./start_dev.sh
# OR use batch file: start_dev.bat
```

The backend will be available at `http://localhost:8000`
API documentation at `http://localhost:8000/docs`

### 3. Frontend Setup

```bash
cd frontend

# Install dependencies and start development server
./start_dev.sh
# OR use batch file: start_dev.bat
# OR manually: npm install && npm run dev
```

The frontend will be available at `http://localhost:3000`

## 🔧 Configuration

### Backend Environment Variables

Create a `.env` file in the `backend/` directory:

```env
# Twilio Configuration (Required for SMS alerts)
TWILIO_ACCOUNT_SID=your_twilio_account_sid
TWILIO_AUTH_TOKEN=your_twilio_auth_token
TWILIO_PHONE_NUMBER=your_twilio_phone_number

# Server Configuration
HOST=0.0.0.0
PORT=8000
DEBUG=True

# CORS Configuration
FRONTEND_URL=http://localhost:3000
```

### Frontend Environment Variables

The frontend uses `.env.local` for configuration:

```env
# Backend API URL
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### Twilio Setup

1. Create a Twilio account at [twilio.com](https://www.twilio.com)
2. Get your Account SID and Auth Token from the Twilio Console
3. Purchase a Twilio phone number for sending SMS
4. Add these credentials to your backend `.env` file

**Note**: SMS alerts will be disabled if Twilio credentials are not configured, but the application will still function for analysis.

## 📁 Project Structure

```
aura-rockfall-analytics/
├── backend/                 # FastAPI backend
│   ├── services/           # Business logic services
│   │   ├── user_registration.py
│   │   ├── file_processing.py
│   │   └── sms_alert.py
│   ├── tests/              # Backend tests
│   ├── main.py             # FastAPI application
│   ├── requirements.txt    # Python dependencies
│   ├── .env.example        # Environment template
│   └── start_dev.*         # Development server scripts
├── frontend/               # Next.js frontend
│   ├── components/         # React components
│   ├── pages/              # Next.js pages
│   ├── services/           # API service layer
│   ├── types/              # TypeScript type definitions
│   ├── utils/              # Utility functions
│   ├── package.json        # Node.js dependencies
│   └── start_dev.*         # Development server scripts
├── fos0.csv               # Test data (unstable condition)
├── fos1.csv               # Test data (stable condition)
└── README.md              # This file
```

## 🔄 Usage Workflow

1. **Registration**: Enter your name and phone number
2. **File Upload**: Upload three required files:
   - DEM image (Digital Elevation Model)
   - Drone image (aerial photography)
   - CSV data file (containing Factor of Safety values)
3. **Analysis**: Click "Analyze Risk" to process the data
4. **Results**: View Factor of Safety value and stability status
5. **Alerts**: Receive SMS alerts for critical conditions (FS < 1)

## 📊 Data Format

The CSV file should contain a "Factor of Safety (FS)" column. Example format:

```csv
Slope Angle (°),Slope Height (m),Pore Water Pressure Ratio,Factor of Safety (FS)
45,10,0.3,0.85
30,15,0.2,1.25
```

## 🧪 Testing

### Backend Tests

```bash
cd backend
python -m pytest tests/ -v
```

### Frontend Tests

```bash
cd frontend
npm test
```

## 🚀 Production Deployment

### Option 1: Docker Deployment (Recommended)

1. **Prerequisites**: Install Docker and Docker Compose

2. **Environment Setup**:
```bash
# Copy and configure environment files
cp backend/.env.example backend/.env
# Edit backend/.env with your Twilio credentials
```

3. **Deploy with Docker Compose**:
```bash
docker-compose up -d
```

The application will be available at:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000

### Option 2: Manual Deployment

#### Backend Deployment

1. **Production Server**:
```bash
cd backend
python start_production.py
```

2. **Or with Gunicorn directly**:
```bash
pip install gunicorn
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

#### Frontend Deployment

1. **Build and Start**:
```bash
cd frontend
npm run build:production
npm start
```

2. **Static Export** (for CDN deployment):
```bash
npm run build
npm run export
```

### Option 3: Cloud Platform Deployment

- **Vercel/Netlify**: Deploy frontend directly from Git repository
- **Heroku**: Use provided Dockerfiles for both services
- **AWS/GCP/Azure**: Deploy using container services with Docker images

## 🔒 Security Considerations

- Environment variables are used for sensitive configuration
- CORS is configured for specific frontend origins
- File upload validation prevents malicious file types
- Phone number validation for SMS functionality
- Error handling prevents information leakage

## 🐛 Troubleshooting

### Common Issues

**Backend won't start:**
- Check Python version (3.9+ required)
- Verify all dependencies are installed: `pip install -r requirements.txt`
- Check if port 8000 is available

**Frontend won't start:**
- Check Node.js version (18+ required)
- Clear node_modules and reinstall: `rm -rf node_modules && npm install`
- Check if port 3000 is available

**SMS alerts not working:**
- Verify Twilio credentials in `.env` file
- Check Twilio account balance and phone number verification
- Review backend logs for Twilio API errors

**File upload issues:**
- Ensure CSV file has "Factor of Safety (FS)" column
- Check file size limits
- Verify file formats (images: jpg, png; data: csv)

### Development Scripts

The project includes platform-specific development scripts:

- **Linux/macOS**: `./start_dev.sh`
- **Windows**: `start_dev.bat`
- **Python**: `python start_dev.py` (cross-platform)

## 📝 API Documentation

When the backend is running, visit `http://localhost:8000/docs` for interactive API documentation powered by FastAPI's automatic OpenAPI generation.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:
- Check the troubleshooting section above
- Review the API documentation at `/docs`
- Check backend logs for detailed error messages
- Ensure all environment variables are properly configured