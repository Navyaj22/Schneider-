# Deployment Guide

## For Sharing the Project

### Step 1: Prepare the Project

Before sharing this project with others, run the cleanup script:

```cmd
cleanup.bat
```

This will remove:
- `backend/venv/` - Python virtual environment
- `frontend/node_modules/` - npm packages  
- `backend/industriaflow.db` - Database file
- `backend/__pycache__/` - Python cache

These folders are large (~500MB+) and machine-specific, so they should be regenerated on each machine.

### Step 2: Zip the Project

After cleanup, zip the entire project folder. The zip should be much smaller (~50MB).

### Step 3: Share## 4. Execution
The project includes a unified launcher:

- **`launcher.bat`**: The only file end-users need to interact with. It handles setup and execution.
- **`setup.bat`**: Called automatically by the launcher for first-time installation.
- **`start.bat`**: Called automatically by the launcher to run the services.
3. **Run `start.bat`** (this starts the dashboard)
4. **Open browser** to https://localhost:5173
5. **Login** with: admin / admin123

## Common Deployment Scenarios

### Scenario 1: Development Machine
- Use `setup.bat` once
- Use `start.bat` every time you want to run

### Scenario 2: Sharing with Team
- Run `cleanup.bat` first
- Zip and share
- Recipient runs `setup.bat` then `start.bat`

### Scenario 3: Multiple Python Versions
If the recipient has a different Python version:
- The setup script will create a new environment with their Python version
- All packages should install correctly (tested on Python 3.10-3.14)

### Scenario 4: Offline Installation
For installing without internet:
1. On a connected machine, download all packages:
   ```cmd
   pip download -r requirements.txt -d packages/
   ```
2. Copy the `packages/` folder to the offline machine
3. Install from local packages:
   ```cmd
   pip install --no-index --find-links=packages/ -r requirements.txt
   ```

## Troubleshooting Common Issues

### Issue: "bcrypt error" or "Login failed"
**Solution**: 
```cmd
cd backend
venv\Scripts\activate
pip install bcrypt==4.0.1
```

### Issue: "numpy not found" on older Python versions
**Latest versions** of numpy, pandas, and scikit-learn require Python 3.10+.
**Solution**: Upgrade Python to 3.11 or higher.

### Issue: Setup fails midway
**Solution**:
1. Run `cleanup.bat`
2. Check internet connection
3. Run `setup.bat` again

### Issue: Different IP addresses
The `start.bat` script opens `https://localhost:5173` which works on any machine.
For network access, users need to find their own IP with `ipconfig`.

## Production Deployment

For production deployment (not local development):

1. **Use a production web server** (not Vite dev server)
   ```cmd
   cd frontend
   npm run build
   ```

2. **Serve with a reverse proxy** (nginx, Apache, IIS)

3. **Use environment variables** for configuration
   - Database connection
   - Secret keys
   - API endpoints

4. **Enable CORS properly** for your domain

5. **Use proper SSL certificates** (not self-signed)

6. **Set up logging and monitoring**

7. **Configure database backups**

## Version Control (Git)

The `.gitignore` file is configured to exclude:
- `venv/`
- `node_modules/`
- `*.db` files
- `__pycache__/`
- IDE configs

This means when you commit to Git, these folders won't be included.

## Updates and Maintenance

### Updating Dependencies

Backend:
```cmd
cd backend
venv\Scripts\activate
pip install --upgrade -r requirements.txt
```

Frontend:
```cmd
cd frontend
npm update
```

### Adding New Features

1. Make your changes
2. Test thoroughly
3. Update README.md if needed
4. Run `cleanup.bat` before sharing

## System Requirements

Minimum:
- **OS**: Windows 10/11, Linux, macOS
- **RAM**: 4GB
- **Storage**: 2GB free space
- **Python**: 3.10+
- **Node.js**: 18+

Recommended:
- **RAM**: 8GB+
- **Python**: 3.11 or 3.12
- **Node.js**: 20 LTS

## Security Notes

1. **Default passwords** should be changed in production
2. **Self-signed certificates** are for development only
3. **API keys** should be stored in environment variables
4. **Database** should be properly secured in production

## Support

For issues, check:
1. Terminal output for error messages
2. Browser console (F12) for frontend errors
3. `http://localhost:8000/docs` for API status
