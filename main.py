from fastapi import FastAPI

app = FastAPI(title="Task API", version="1.0")

@app.get("/")
async def root():
    return {"message": "Hello, server is running!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)