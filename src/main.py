from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import random

app = FastAPI(
    title="ML Inference API",
    description="A simple mock Machine Learning Inference API built for ArgoCD GitOps demonstration.",
    version="1.0.0"
)

class InferenceRequest(BaseModel):
    feature_1: float
    feature_2: float
    feature_3: float

class InferenceResponse(BaseModel):
    prediction: int
    confidence: float

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/predict", response_model=InferenceResponse)
def predict(request: InferenceRequest):
    # Mock ML prediction logic
    # In a real scenario, you would load a scikit-learn or PyTorch model here.
    prediction = random.choice([0, 1])
    confidence = round(random.uniform(0.70, 0.99), 2)
    
    return InferenceResponse(
        prediction=prediction,
        confidence=confidence
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
