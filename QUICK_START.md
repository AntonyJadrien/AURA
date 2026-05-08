# 🚀 AURA Quick Start Guide

## One-Command Project Startup

### **Option 1: Complete Project (Recommended)**
```bash
# From project root directory (E:\sih4)
python start_project.py
```
This will:
- ✅ Start both backend and frontend servers
- ✅ Install all dependencies automatically
- ✅ Open browser to http://localhost:3000
- ✅ Handle all setup for you

### **Option 2: Individual Servers**

**Backend Only:**
```bash
cd backend
python start_dev.py
```

**Frontend Only:**
```bash
cd frontend
node start_dev.js
```

---

## 📍 Access Points

After running the startup script:

- **🌐 Main Application:** http://localhost:3000
- **🔬 Geotechnical Analysis:** http://localhost:3000/geotechnical-analysis
- **🔧 Backend API:** http://localhost:8000
- **📖 API Documentation:** http://localhost:8000/docs

---

## 🎯 Quick Usage

### **1. User Registration**
- Go to http://localhost:3000
- Fill in your name and phone number
- Click "Register"

### **2. Geotechnical Analysis**
- Go to http://localhost:3000/geotechnical-analysis
- Click "Login" and enter your phone number
- Upload DEM and drone image files
- Configure zone parameters
- Run analysis and view results

### **3. User Profile & Sharing**
- Click "My Profile" to view analysis history
- Share analyses with other users
- Manage permissions and access

---

## 🛠️ What the Scripts Do

### **start_project.py**
- Checks project structure
- Installs Python dependencies automatically
- Installs Node.js dependencies automatically
- Creates environment files
- Starts both servers
- Opens browser automatically
- Handles graceful shutdown

### **backend/start_dev.py**
- Installs required Python packages
- Creates .env file
- Creates necessary directories
- Starts FastAPI server on port 8000

### **frontend/start_dev.js**
- Checks Node.js version
- Installs npm dependencies
- Creates .env.local file
- Starts Next.js development server on port 3000

---

## 🔧 Troubleshooting

### **Port Already in Use**
```bash
# Kill processes on ports
netstat -ano | findstr :8000
netstat -ano | findstr :3000
# Kill by PID: taskkill /PID <PID> /F
```

### **Python Dependencies Issues**
```bash
# Install manually if needed
pip install fastapi uvicorn python-multipart pydantic python-dotenv
pip install pillow numpy pandas scikit-learn pytest
```

### **Node.js Dependencies Issues**
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### **TensorFlow Issues**
```bash
cd crack_probability
python fix_tensorflow_install.py
```

---

## 🎉 Features Available

✅ **User Authentication & Registration**
✅ **Geotechnical Risk Analysis**
✅ **DEM Processing & Zone Creation**
✅ **Crack Detection using U-Net**
✅ **Factor of Safety Prediction**
✅ **Interactive Risk Maps**
✅ **Analysis Sharing & Collaboration**
✅ **User Permissions & Access Control**
✅ **Analysis History Tracking**
✅ **Download Reports (PNG, PDF, CSV)**
✅ **SMS Alerts (with Twilio setup)**

---

## 🚨 Stop Servers

Press **Ctrl+C** in the terminal where you ran the startup script.

The script will automatically:
- Stop both servers gracefully
- Clean up processes
- Show shutdown confirmation

---

## 📞 Need Help?

If you encounter issues:
1. Check that you're in the correct directory (E:\sih4)
2. Ensure Python 3.8+ and Node.js 16+ are installed
3. Check the console output for specific error messages
4. Try running individual server scripts to isolate issues

**Happy analyzing! 🎯**