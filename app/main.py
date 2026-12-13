from fastapi import FastAPI, HTTPException
from app.schemas import Transaction
from app.predictor import FraudPredictor

app = FastAPI(
    title="Credit Card Fraud Detection API",
    description="ONNX-based fraud detection inference service",
    version="1.0.0"
)

predictor = FraudPredictor()


@app.get("/")
def home():
    return {
        "message": "Credit Card Fraud Detection API",
        "status": "running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy",
        "model_available": predictor.session is not None
    }


@app.post("/predict")
def predict(transaction: Transaction):
    try:
        result = predictor.predict(transaction)
        return {
            "status": "success",
            "prediction": str(result)
        }
    except RuntimeError as error:
        raise HTTPException(
            status_code=503,
            detail=str(error)
        )
