from fastapi import FastAPI

app = FastAPI(
    title="Cogitoly Trends API"
)

@app.get("/")
async def root():
    return {"message": "Cogitoly Trends API"}
    
@app.get("/health")
async def health():
    return {"status": "ok"}