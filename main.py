from fastapi import FastAPI
from agent.agent_controller import router

app = FastAPI()
app.include_router(router)



@app.get('/')
async def home():
    return {
        "message": "AI Agent Course is running!"
    }
