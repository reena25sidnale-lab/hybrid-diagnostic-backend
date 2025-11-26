from fastapi import FastAPI
from models import ScanResult
from database import db
from firebase_admin import firestore

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hybrid Diagnostic API Working!"}

# Save scan result
@app.post("/save-result/{user_id}")
def save_result(user_id: str, result: ScanResult):
    data = result.dict()
    data["timestamp"] = firestore.SERVER_TIMESTAMP

    db.collection("users").document(user_id).collection("results").add(data)

    return {"status": "success", "message": "Scan Saved"}

# Fetch history
@app.get("/history/{user_id}")
def history(user_id: str):
    docs = db.collection("users")\
             .document(user_id)\
             .collection("results")\
             .order_by("timestamp", direction=firestore.Query.DESCENDING)\
             .get()

    results = [{**doc.to_dict(), "id": doc.id} for doc in docs]

    return {"status": "success", "results": results}
