# Intelligent Server Health & Auto-Remediation System

## Overview
A production-style Python daemon that continuously monitors server health and
automatically remediates failures using SRE best practices.

## Features
- CPU, RAM, and Disk monitoring (psutil)
- Linux service health monitoring (systemd)
- Automatic service restart with retry logic
- Failure escalation with CRITICAL logging
- Persistent logging for audits and debugging
- Runs as a systemd daemon
- Auto-starts on system boot
- Auto-restarts on crash

## Tech Stack
- Python
- psutil
- systemd
- subprocess
- logging

## Architecture
- monitor/ → system metrics
- remediation/ → auto-healing logic
- logs/ → incident history
- systemd service for deployment

## Deployment
```bash
sudo systemctl daemon-reload
sudo systemctl start server_guard
sudo systemctl enable server_guard
