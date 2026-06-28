# IndustriaFlow - Architecture Overview

> **Low-Code Industrial Automation Platform**  
> Schneider Electric Hackathon 2025

---

## 🎯 What Is IndustriaFlow?

IndustriaFlow is a **production-ready industrial automation platform** that enables factory operators and engineers to monitor, control, and automate industrial devices through an intuitive web-based interface—**without writing code**.

Think of it as a **command center** for your factory floor: you see everything happening in real-time, get warned before problems occur, and can set up automated workflows by simply dragging and dropping.

---

## 🏗️ High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                              USER DEVICES                                    │
│                    (Browser / Mobile / Tablet)                               │
└─────────────────────────────────────────────────────────────────────────────┘
                                     │
                                     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         FRONTEND (React Dashboard)                           │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐       │
│  │Dashboard │  │ Devices  │  │ Alerts   │  │Workflows │  │Analytics │       │
│  │   View   │  │ Manager  │  │  System  │  │ Builder  │  │  Charts  │       │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘  └──────────┘       │
└─────────────────────────────────────────────────────────────────────────────┘
                          │ REST API + WebSocket │
                          ▼                      ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                         BACKEND (FastAPI Server)                             │
│  ┌─────────────────────┐  ┌─────────────────────┐  ┌──────────────────────┐ │
│  │    API Layer        │  │   Business Logic    │  │    ML Engine         │ │
│  │  (REST Endpoints)   │  │  (Device, Alerts,   │  │ (Predictive          │ │
│  │                     │  │   Workflows, Users) │  │  Maintenance)        │ │
│  └─────────────────────┘  └─────────────────────┘  └──────────────────────┘ │
│  ┌─────────────────────┐  ┌─────────────────────┐  ┌──────────────────────┐ │
│  │   WebSocket Hub     │  │   Simulation        │  │    Security          │ │
│  │  (Real-time Push)   │  │   Engine            │  │    Module            │ │
│  └─────────────────────┘  └─────────────────────┘  └──────────────────────┘ │
└─────────────────────────────────────────────────────────────────────────────┘
                                     │
                                     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                            DATA LAYER                                        │
│              ┌───────────────────────────────────────┐                       │
│              │          SQLite Database              │                       │
│              │   (Devices, Users, Alerts, Logs,      │                       │
│              │    Workflows, Audit Trail)            │                       │
│              └───────────────────────────────────────┘                       │
└─────────────────────────────────────────────────────────────────────────────┘
                                     │
                                     ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                      INDUSTRIAL DEVICES (Factory Floor)                      │
│     ┌──────────┐    ┌──────────┐    ┌──────────┐    ┌──────────┐            │
│     │  Sensors │    │   PLCs   │    │  Motors  │    │  Pumps   │            │
│     └──────────┘    └──────────┘    └──────────┘    └──────────┘            │
│              (Connected via MQTT / Modbus Protocols)                         │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 🧩 Core Components

### 1. **Frontend Dashboard** (React + Vite)
The user-facing web application that provides:

| Module | Purpose |
|--------|---------|
| **Dashboard** | Real-time overview of all devices, status indicators, live metrics |
| **Devices** | Add, configure, and manage industrial devices |
| **Alerts** | View and manage system alerts and notifications |
| **Workflows** | Visual drag-and-drop automation builder |
| **Analytics** | Charts, trends, and historical data analysis |
| **Predictive** | ML-powered predictions for maintenance needs |
| **Logs** | System event logs and audit trail |
| **Security** | Video recordings and access monitoring |
| **Settings** | User management and system configuration |

---

### 2. **Backend Server** (Python FastAPI)
The brain of the system that handles:

| Module | Responsibility |
|--------|----------------|
| **Auth** | User authentication, JWT tokens, role-based access |
| **Devices** | Device CRUD, protocol handling (MQTT/Modbus) |
| **Alerts** | Alert generation, thresholds, notifications |
| **Simulation** | Device simulation for testing/demo |
| **Analytics** | Data aggregation, trend computation |
| **Predictive** | ML models for anomaly detection |
| **Workflows** | Automation rule processing |
| **Audit** | Complete action logging for compliance |
| **Security** | Security camera recording management |

---

### 3. **Real-Time Communication** (WebSocket)
Live updates without page refresh:
- Device status changes push instantly to dashboard  
- Alerts appear immediately when triggered  
- Simulation data streams in real-time  

---

### 4. **Data Storage** (SQLite)
Simple, file-based database storing:
- User accounts and permissions  
- Device configurations  
- Alert definitions and history  
- Workflow rules  
- Audit logs  

---

## 🔄 Data Flow

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   Factory    │────▶│    Backend   │────▶│   Database   │────▶│   Frontend   │
│   Devices    │     │   (Process)  │     │   (Store)    │     │  (Display)   │
└──────────────┘     └──────────────┘     └──────────────┘     └──────────────┘
      │                     │                                         │
      │                     │◀────────────────────────────────────────│
      │                     │         User Actions (Configure,        │
      │◀────────────────────│         Control, Create Workflows)      │
      │   Control Commands  │                                         │
```

**Sensor Data Path:**
1. Physical sensors send readings (temperature, pressure, etc.)
2. Backend receives via MQTT/Modbus protocols
3. Data stored in database, processed for alerts
4. Dashboard updated via WebSocket in real-time

**User Action Path:**
1. User clicks button in dashboard (e.g., "Turn on Motor")
2. Frontend sends API request to backend
3. Backend validates, processes, sends command to device
4. Action logged in audit trail

---

## 🎨 Key Features at a Glance

| Feature | What It Does |
|---------|--------------|
| **No-Code Automation** | Build automation rules by dragging blocks, no programming needed |
| **Live Monitoring** | See all device statuses updating in real-time |
| **Smart Alerts** | Get notified when values cross thresholds |
| **Predictive Maintenance** | ML identifies failing equipment before breakdown |
| **Role-Based Access** | Admin, Engineer, Operator, Viewer permission levels |
| **Audit Trail** | Every action recorded for compliance and review |
| **Security Recordings** | Video capture for physical security monitoring |
| **Works Offline** | Local-first architecture, no cloud dependency |

---

## 👥 User Roles

| Role | Can Do |
|------|--------|
| **Admin** | Full system access, user management, all configurations |
| **Engineer** | Create workflows, configure devices, view analytics |
| **Operator** | Monitor dashboard, acknowledge alerts, basic controls |
| **Viewer** | Read-only access to dashboard and reports |

---

## 🛠️ Technology Stack

**Frontend:**
- React (UI Framework)
- Vite (Build Tool)
- Material-UI (Component Library)
- WebSocket (Real-time Updates)

**Backend:**
- Python 3.10+
- FastAPI (API Framework)
- SQLAlchemy (Database ORM)
- Scikit-learn (ML/Predictions)
- Paho-MQTT (Device Communication)

**Infrastructure:**
- SQLite (Database)
- JWT (Authentication)
- HTTPS (Security)

---

## 📦 Project Structure

```
IndustriaFlow/
│
├── frontend/                 # React Web Application
│   ├── src/
│   │   ├── pages/           # UI Screens (Dashboard, Devices, etc.)
│   │   ├── services/        # API Communication Layer
│   │   ├── components/      # Reusable UI Components
│   │   └── context/         # Application State Management
│   └── ...
│
├── backend/                  # Python API Server
│   ├── api/                 # API Route Handlers
│   ├── models/              # Database Models
│   ├── services/            # Business Logic
│   └── main.py              # Application Entry Point
│
├── launcher.bat             # One-Click Start (Windows)
├── setup.bat                # Automated Setup Script
└── cleanup.bat              # Prepare for Distribution
```

---

## 🚀 How It All Works Together

1. **Launch** → `launcher.bat` starts both frontend and backend servers
2. **Connect** → User opens browser, sees live dashboard
3. **Authenticate** → Login with role-based credentials
4. **Monitor** → Dashboard shows all devices with live status
5. **Automate** → Create workflows in visual builder
6. **Alert** → System notifies when issues arise
7. **Predict** → ML models identify potential failures
8. **Audit** → All actions logged for review

---

> **IndustriaFlow**: Bringing factory automation into the hands of everyone—no coding required.
