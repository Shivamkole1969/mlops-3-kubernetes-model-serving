from fastapi import FastAPI
from pydantic import BaseModel
import numpy as np

# In an actual setup, this model would be downloaded from MLflow or S3
# For this code-along, we'll pretend it's a loaded scikit-learn model
class DummyModel:
    def predict(self, features):
        # A pseudo-prediction logic
        score = sum(features) / len(features)
        return int(score > 5)

model = DummyModel()
app = FastAPI(title="ML Serving API", version="1.0")

class PredictionRequest(BaseModel):
    features: list[float]

@app.get("/health")
def health_check():
    return {"status": "healthy", "model_version": "v1.0.0"}

@app.post("/predict")
def predict(request: PredictionRequest):
    try:
        prediction = model.predict(request.features)
        return {
            "prediction": prediction,
            "status": "success"
        }
    except Exception as e:
        return {"error": str(e), "status": "failed"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
