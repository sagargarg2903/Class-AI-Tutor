from fastapi import FastAPI, HTTPException, Form
from agent import ChatAgent

app = FastAPI()

chat_agent = ChatAgent()

@app.post("/chat")
async def chat(
    query: str = Form(...)
):
    print(f"[INPUT] Query: {query[:100]}" + ("..." if len(query) > 100 else ""))
    try:
        if not query.strip():
            raise HTTPException(status_code=400, detail="Query cannot be empty")
        
        result = await chat_agent.run(query)
        print(f"[OUTPUT] Answer: {result[:100]}" + ("..." if len(result) > 100 else ""))
        
        return {"answer": result}
    
    except HTTPException:
        raise
    except Exception as e:
        print(f"[ERROR] {type(e).__name__}: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))