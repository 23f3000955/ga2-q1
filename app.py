from fastapi import FastAPI, Query, Request
from fastapi.middleware.cors import CORSMiddleware
import time
import uuid

app = FastAPI()

# Your assigned values
ALLOWED_ORIGIN = "https://dash-lzvqib.example.com"
EMAIL = "23f3000955@ds.study.iitm.ac.in"

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=[ALLOWED_ORIGIN],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Middleware to add required headers
@app.middleware("http")
async def add_custom_headers(request: Request, call_next):
    start_time = time.perf_counter()

    response = await call_next(request)

    process_time = time.perf_counter() - start_time

    response.headers["X-Request-ID"] = str(uuid.uuid4())
    response.headers["X-Process-Time"] = f"{process_time:.6f}"

    return response

# Stats endpoint
@app.get("/stats")
def get_stats(values: str = Query(...)):
    numbers = [int(x) for x in values.split(",") if x]

    return {
        "email": EMAIL,
        "count": len(numbers),
        "sum": sum(numbers),
        "min": min(numbers),
        "max": max(numbers),
        "mean": sum(numbers) / len(numbers),
    }