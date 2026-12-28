# HeatShield Vancouver

A machine learning-powered application helping Vancouver
residents explore local heat conditions, find cooling
resources and plan outdoor activities.

## Project motivation

Extreme heat can affect residents differently depending
on their location, surrounding infrastructure and access
to cooling resources.

HeatShield investigates how environmental data, machine
learning and graph algorithms can support everyday
decisions during hot weather.

## Planned features

- Local temperature forecasting
- Interactive cooling resource map
- Heat-aware walking route comparisons
- Outdoor activity planning
- Municipal cooling infrastructure analysis

## Technology stack

### Frontend

- React
- JavaScript
- Vite
- Tailwind CSS (planned)

### Backend

- Python
- FastAPI
- SQLite (planned)

### Data science

- Pandas
- NumPy
- Scikit-learn (planned)
- GeoPandas (planned)

## Development status

Day 1 — Project architecture and development environment.

The React frontend and FastAPI backend currently run
independently using simulated data.

## Local development

### Backend

From the project root:

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r backend/requirements.txt
    python -m uvicorn backend.app.main:app --reload

API documentation:

    http://127.0.0.1:8000/docs

### Frontend

From the project root in another terminal:

    cd frontend
    npm ci
    npm run dev

Open the local URL displayed by Vite.

## Limitations

This is a development prototype.

All current weather observations and facility counts
are simulated. The application does not provide official
weather warnings or verified emergency guidance.