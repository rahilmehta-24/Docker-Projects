# Multi-container application - Flask Development Environment

A containerized Flask development environment using Docker Compose. Features hot-reload for development, SQLite database persistence, and volume mounting for live code changes.

## Project Structure
```
Multi-container application/
│── app.py              # Flask application with SQLite demo
│── Dockerfile          # Python image configuration
│── docker-compose.yml  # Development environment setup
│── requirements.txt    # Python dependencies
└── data/              # Persistent SQLite database storage
```

## Features
- Flask development server with hot-reload
- SQLite database with persistent storage
- Volume mounting for live code editing
- Python 3.10 with common data science packages

## Prerequisites
- Docker and Docker Compose
- Git (optional, for version control)

## Quick Start

1. Clone or download this project
2. Start the development server:

```powershell
docker-compose up
```

3. Visit http://localhost:5000 in your browser
4. Edit `app.py` - changes will reload automatically

## Development

### Environment Setup
The development environment is configured in `docker-compose.yml`:
- Flask runs in development mode with debug/reload
- Application code is mounted at `/app`
- SQLite database persists in `./data`
- Port 5000 is exposed for web access

### Dependencies
Python packages (from `requirements.txt`):
- Flask - Web framework
- pandas, numpy - Data processing
- mysql-connector-python - Database connectivity
- Additional supporting packages

To add new dependencies:
1. Add them to `requirements.txt`
2. Rebuild the container:
```powershell
docker-compose build
```

### Database
The app uses SQLite stored in the `./data` directory. This ensures:
- Data persists between container restarts
- Database file is accessible from the host
- Easy backup and version control

### Common Commands

Start the development server:
```powershell
docker-compose up
```

Start in detached mode:
```powershell
docker-compose up -d
```

View logs:
```powershell
docker-compose logs
```

Stop all services:
```powershell
docker-compose down
```

Rebuild after requirements change:
```powershell
docker-compose build
```

## Troubleshooting

### Container won't start
- Check if port 5000 is already in use
- Ensure the `data` directory exists and is writable
- Try removing old containers: `docker-compose down`

### Changes not reflecting
- Verify file mounting in `docker-compose.yml`
- Check Docker Desktop file sharing settings
- Ensure you're editing files in the mounted directory

### Database errors
- Check if `data` directory exists and has write permissions
- Verify SQLite connection string in `app.py`
- Try recreating the database file

## Extending the Project

### Adding Routes
Edit `app.py` to add new endpoints:
```python
@app.route('/new-endpoint')
def new_function():
    return "New feature!"
```

### Database Schema
To initialize or update the database schema:
1. Create a `schema.sql` file
2. Add initialization code to `app.py`
3. Mount the schema file in `docker-compose.yml`

### Production Deployment
For production:
- Remove volume mounts
- Set `FLASK_ENV=production`
- Use a production-grade server (gunicorn/uwsgi)
- Consider using PostgreSQL/MySQL instead of SQLite

## License
MIT - Feel free to use and modify for your projects.