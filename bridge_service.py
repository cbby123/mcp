from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from mcp_server import get_weather

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/weather")
def api_weather(city: str):
    return get_weather(city)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)