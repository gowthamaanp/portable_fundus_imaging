# Scripts

This directory contains utility scripts for the Diabetic Retinopathy Detection System.

## Available Scripts

### setup_environment.sh

Sets up the required dependencies and environment for the project. Useful for initial installation on Linux/macOS systems, especially for the Raspberry Pi hardware component.

Usage:

```bash
./setup_environment.sh
```

### update_repo.sh

Updates the local repository with the latest changes from the remote repository.

Usage:

```bash
./update_repo.sh
```

### start_file_server.sh

Starts a simple HTTP server for file transfer from the device.

Usage:

```bash
./start_file_server.sh
```

## Notes for Windows Users

These scripts are designed for Linux/macOS environments. For Windows users:

1. You can run these scripts using Git Bash, WSL (Windows Subsystem for Linux), or Cygwin.
2. Alternatively, refer to the equivalent PowerShell commands below:

### PowerShell Equivalents

**Install Dependencies:**

```powershell
pip install -r requirements.txt
```

**Start File Server:**

```powershell
python -m http.server 8000
```
