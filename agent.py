from mcp_client import list_mcp_tools, call_mcp_tool
from llm_ollama import call_llm
from langchain_core.messages import AIMessage
from prompt import get_prompt

class ChatAgent:
    
    def needs_tool_execution(self, llm_response: AIMessage) -> bool:
        """Check if the LLM response contains tool calls that need to be executed."""
        return bool(llm_response.tool_calls)
    
    async def run(self, query: str) -> str:
        """Main agent execution flow."""
        try:
            # Get available tools
            print("[STEP 1] Fetching available tools...")
            tools_response = await list_mcp_tools()
            print(f"[STEP 1] Found {len(tools_response.tools)} tools")
            
            # Format tools
            print("[STEP 2] Formatting tools...")
            tools = [
                {
                    "type": "function",
                    "function": {
                        "name": tool.name,
                        "description": tool.description,
                        "parameters": tool.inputSchema,
                    },
                }
                for tool in tools_response.tools
            ]
            print(f"[STEP 2] Tools formatted successfully")
            
            # Generate prompt
            print("[STEP 3] Generating prompt...")
            custom_prompt = get_prompt(query)
            print(f"[STEP 3] Prompt ready ({len(custom_prompt)} chars)")
            
            # First LLM call
            print("[STEP 4] Calling LLM (decision making)...")
            llm_response = call_llm(custom_prompt, tools)
            print("[STEP 4] LLM response received")
            
            # Check if tools needed
            if self.needs_tool_execution(llm_response):
                tool_call = llm_response.tool_calls[0]
                tool_name = tool_call['name']
                tool_args = tool_call.get('args', {})
                
                print(f"[STEP 5a] Executing tool: {tool_name}")
                print(f"[INPUT] Tool args: {str(tool_args)[:60]}" + ("..." if len(str(tool_args)) > 60 else ""))
                
                # Execute tool
                tool_result = await call_mcp_tool(
                    tool_name=tool_name,
                    arguments=tool_args
                )
                print(f"[OUTPUT] Tool result: {str(tool_result)[:60]}" + ("..." if len(str(tool_result)) > 60 else ""))
                
                # Second LLM call with tool result
                print("[STEP 5b] Calling LLM with tool result...")
                custom_prompt = get_prompt(query, tool_result)
                llm_response = call_llm(custom_prompt, tools)
                final_answer = llm_response.content
                print("[STEP 5b] Final answer generated")
            else:
                print("[STEP 5] No tools needed - direct response")
                final_answer = llm_response.content
            
            return final_answer
        
        except Exception as e:
            raise
