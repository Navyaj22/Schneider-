# IndustriaFlow

**Low-Code Industrial Automation Platform**

> Schneider Electric Hackathon 2025

A production-ready platform for industrial automation with real-time monitoring, ML-powered predictive maintenance, and visual workflow automation.

## 🚀 Quick Start

### Prerequisites
- **Python 3.10+** (tested on 3.11, 3.12, and 3.14)
- **Node.js 18+** 
- **Windows** (for automated setup scripts)

### Automated Quick Start (Windows)

1. **Download and Extract** the project.
2. Double-click **`launcher.bat`**.
   - This script will automatically set up everything (Python, Node.js, Dependencies) if it's the first run.
   - It will then start the application.
3. The dashboard will open automatically in your browser.

> **Note**: If prompted for Administrator privileges, please click **Yes**. This is required to install necessary dependencies (Python/Node.js) on your system.

4. **Login:** admin / admin123

### Manual Setup (Linux/Mac)

**Backend:**
```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload
```

**Frontend:**
```bash
cd frontend
npm install  
npm run dev
```

## 📋 Access Points

| Service | URL |
|---------|-----|
| Dashboard | https://localhost:5173 |
| API | http://localhost:8000 |
| API Docs | http://localhost:8000/docs |

## 🔐 Login Credentials

| Role | Username | Password |
|------|----------|----------|
| Admin | admin | admin123 |
| Engineer | engineer1 | eng123 |
| Operator | operator1 | op123 |
| Viewer | viewer1 | view123 |

## 🎯 Features

- ✅ Real-time Dashboard with live device monitoring
- ✅ Visual Workflow Builder (drag-drop automation)
- ✅ Device Management (MQTT, Modbus support)
- ✅ Smart Alert System with notifications
- ✅ Predictive Maintenance (ML-powered anomaly detection)
- ✅ User Management (role-based access control)
- ✅ Audit Logs & Security Features

## 📁 Project Structure

```
IndustriaFlow/
├── backend/              # FastAPI server
│   ├── api/             # Routes
│   ├── models/          # Database models
│   └── requirements.txt # Dependencies
├── frontend/            # React dashboard
├── setup.bat           # Auto setup
├── start.bat           # Start servers
└── cleanup.bat         # Prepare for sharing
```

## 🔧 Troubleshooting

### Login Failed
```cmd
cd backend
venv\Scripts\activate
pip install bcrypt==4.0.1
```

### Security Warning in Browser
This is normal for local HTTPS development. Click "Advanced" → "Proceed to localhost".

### Setup Fails
1. Run `cleanup.bat`
2. Check internet connection
3. Run `setup.bat` again

## 📦 Sharing This Project

1. Run `cleanup.bat` to remove environment folders
2. Zip the project folder
3. Recipient runs `setup.bat` then `start.bat`

See `DEPLOYMENT.md` for detailed instructions.

## 📱 Mobile/Network Access

1. Find your IP: `ipconfig` (e.g., 192.168.1.100)
2. On phone (same WiFi): `https://YOUR-IP:5173`
3. Accept security warning
4. Login with admin / admin123

## 🛠️ Technology Stack

**Backend:** FastAPI, SQLAlchemy, Scikit-learn, Paho-MQTT  
**Frontend:** React, Vite, HTTPS

## 🆘 Need Help?

- Check `DEPLOYMENT.md` for detailed guides
- Terminal output shows error messages
- Browser console (F12) for frontend errors
- API docs: http://localhost:8000/docs

## 📄 License

MIT License
