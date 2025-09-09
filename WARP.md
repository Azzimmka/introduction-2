# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Project Overview

This is a Django 5.2.6 beginner project designed for learning Django fundamentals. It follows Django's standard MVT (Model-View-Template) architecture with a single `main` app that serves a styled homepage.

**Key Architecture:**
- **Project**: `mysite/` - Main Django project container with settings and root URL configuration
- **App**: `main/` - Single Django app containing views, templates, and URL patterns
- **Database**: SQLite3 (default Django database for development)
- **Templates**: App-specific template structure (`main/templates/main/`)
- **Virtual Environment**: `venv/` directory (must be activated before running commands)

## Essential Commands

### Environment Setup
```bash
# Activate virtual environment (REQUIRED before any Django commands)
source venv/bin/activate

# Install dependencies 
pip install -r requirements.txt

# Apply database migrations
python manage.py migrate
```

### Development Server
```bash
# Start development server (default: http://127.0.0.1:8000/)
python manage.py runserver

# Start on specific port
python manage.py runserver 8080
```

### Database Operations
```bash
# Create migrations after model changes
python manage.py makemigrations

# Apply migrations to database
python manage.py migrate

# Create superuser for admin access
python manage.py createsuperuser
```

### Testing and Development
```bash
# Run all tests
python manage.py test

# Run tests for specific app
python manage.py test main

# Check for common issues
python manage.py check

# Open Django interactive shell
python manage.py shell
```

## Code Architecture

### URL Routing Flow
1. **Root URLs** (`mysite/urls.py`): Routes requests to app-specific URL configurations
   - `/admin/` → Django admin interface
   - `/` → Delegates to `main.urls`

2. **App URLs** (`main/urls.py`): Maps specific patterns to view functions
   - `/` → `views.home` (homepage)

### View Structure
- **Function-based views** in `main/views.py`
- Views use `render()` to combine templates with context data
- Context data passed as dictionary to templates

### Template Organization
- Templates follow Django's app-specific structure: `main/templates/main/`
- `home.html` includes embedded CSS and Django template syntax
- Uses template variables with `{{ variable_name }}` syntax

### Settings Configuration
- **Database**: SQLite3 with file at `db.sqlite3`
- **Installed Apps**: Includes Django defaults + `main` app
- **Debug Mode**: Enabled (DEBUG=True)
- **Templates**: Uses Django's default template engine with APP_DIRS=True

## Development Guidelines

### Adding New Views
1. Create view function in `main/views.py`
2. Add URL pattern in `main/urls.py`
3. Create corresponding template in `main/templates/main/`

### Working with Models
- Define models in `main/models.py`
- Run `python manage.py makemigrations` after model changes
- Apply with `python manage.py migrate`

### Template Development
- Follow the existing template structure in `main/templates/main/`
- Use Django template syntax for dynamic content
- Embedded CSS is acceptable for this beginner project

### Virtual Environment
- **Always activate venv before running Django commands**: `source venv/bin/activate`
- All Django dependencies are isolated within `venv/`
- If commands fail with import errors, check that venv is activated

## Common Troubleshooting

### Server Won't Start
- Ensure virtual environment is activated
- Check if port 8000 is already in use
- Run `python manage.py check` for configuration issues

### Template Not Found Errors
- Verify template path matches: `main/templates/main/template_name.html`
- Confirm `main` app is in `INSTALLED_APPS` (already configured)

### Import/Module Errors
- Activate virtual environment: `source venv/bin/activate`
- Reinstall dependencies: `pip install -r requirements.txt`
