from fastapi import FastAPI

app = FastAPI(title="logistics-route-optimizer")


@app.get("/health")
def health():
    return {"service": "logistics-route-optimizer", "status": "ok"}
