from fastapi import FastAPI

app = FastAPI(
    title="Credit Card Fraud Detection API",
    description="ONNX-based fraud detection service",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Credit Card Fraud Detection API",
        "status": "running"
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
