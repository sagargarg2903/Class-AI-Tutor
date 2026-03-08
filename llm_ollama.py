from typing import List, Dict, Any, Optional
from langchain_ollama import ChatOllama

MODEL_NAME = "qwen2.5:7b-instruct"

llm = ChatOllama(
    model=MODEL_NAME,
    base_url="http://localhost:11434",
    temperature=0,
)

def call_llm(
    input: str,
    tools: Optional[List[Dict[str, Any]]] = None,
):
    print(f"[LLM INPUT] {input[:80]}" + ("..." if len(input) > 80 else ""))
    try:
        if tools:
            response = llm.bind_tools(tools).invoke(input)
        else:
            response = llm.invoke(input)
        
        if hasattr(response, 'tool_calls') and response.tool_calls:
            print(f"[LLM OUTPUT] Tool call: {response.tool_calls[0]['name']}")
        else:
            print(f"[LLM OUTPUT] {str(response.content)[:80]}" + ("..." if len(str(response.content)) > 80 else ""))
        
        return response
    
    except Exception as e:
        raise
