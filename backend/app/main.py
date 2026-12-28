from fastapi import FastAPI

app = FastAPI(
    title = "HeatShield Vancouver API",
    description=(
        "API for exploring Vancouver heat conditions, "
        "cooling resources and walking routes."
    ),
    version="0.1.0"
)

@app.get("/")
def read_root():
    return {
        "name": "HeatShield Vancouver",
        "description": "Explore heat conditions and cooling resources",
        "version": "0.1.0"
        }

@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "service": "HeatShield API"
    }

@app.get("/demo")
def get_demo():
    return {
        "city": "Vancouver",
        "temperature_c": 34,
        "nearby_cooling_centres": 5,
        "nearby_water_fountains": 12,
        "is_demo": True
    }

@app.get("/neighbourhood")
def get_neighbourhood():
    return {
        "name": "Kitsilano",
        "cooling_centres": 3,
        "water_fountains": 8,
        "parks": 5,
        "is_demo": True
    }
