# How to Use Swiggy MCP Server (and Other MCP Servers)

## Quick Summary
You can now run **multiple MCP servers** simultaneously and your agent will use tools from all of them!

---

## **Option 1: MOCK SERVER (Recommended for Learning)**

### Setup
```bash
# Already set up! Just run:
python mock_mcp_server.py
```

### Features
- ✅ No external API keys needed
- ✅ Simple tools for learning
- ✅ Runs locally on `http://127.0.0.1:8002/sse`

### Tools Available
- `get_time` - Current date/time
- `calculate` - Math expressions (e.g., "2 + 3 * 4")
- `get_fact` - Random interesting facts
- `temperature_convert` - Convert Celsius ↔ Fahrenheit

---

## **Option 2: SWIGGY MCP SERVER (Real-World Example)**

### Prerequisites
- Git installed
- Node.js & npm (or Python - check Swiggy repo)
- Swiggy API credentials (if required)

### Step-by-Step Setup

#### 1. Clone the Repository
```bash
# In a separate directory (outside your project)
git clone https://github.com/Swiggy/swiggy-mcp-server-manifest.git
cd swiggy-mcp-server-manifest
```

#### 2. Install Dependencies
```bash
# Check the README for the correct command, usually:
npm install
# or if Python-based:
pip install -r requirements.txt
```

#### 3. Configure (if needed)
- Check the repo's README for any API key setup
- Some servers may require environment variables
- Example: `SWIGGY_API_KEY=your_key_here`

#### 4. Start the Server
```bash
# Check the repo's README for exact command, usually:
npm start
# or
npm run start
# or
python server.py
```

**Important:** Note the port it starts on (likely 8003 or 8001)

#### 5. Enable in Your Project

In [mcp_client.py](mcp_client.py), uncomment the Swiggy line:
```python
MCP_SERVERS = [
    "http://127.0.0.1:8000/sse",     # Local server
    "http://127.0.0.1:8002/sse",     # Mock server
    "http://127.0.0.1:8003/sse",     # Swiggy MCP (adjust port if needed!)
]
```

### Tools Available (Example)
The Swiggy MCP server likely provides:
- Restaurant search
- Menu browsing
- Order tracking
- Delivery status
- And more food-ordering related tools

---

## **Terminal Setup for Full System**

You'll need **4 terminals running simultaneously**:

```
Terminal 1: Your local MCP server (port 8000)
$ [Your local server startup command]

Terminal 2: Mock MCP server (port 8002)
$ python mock_mcp_server.py

Terminal 3: Swiggy MCP server (port 8003)
$ cd swiggy-mcp-server-manifest && npm start

Terminal 4: FastAPI application (port 9001)
$ uvicorn main:app --reload --port 9001
```

---

## **How It Works**

```
Your Request
    ↓
FastAPI Server (port 9001)
    ↓
ChatAgent
    ↓
Connected to Multiple MCP Servers:
    ├─ Local Server (8000)
    ├─ Mock Server (8002)
    └─ Swiggy Server (8003)
    ↓
Agent discovers ALL tools from all servers
    ↓
LLM decides which tool to use
    ↓
Tool executes and returns result
    ↓
LLM generates final answer
    ↓
Response back to you
```

---

## **Testing Swiggy Integration**

Once all servers are running, test with:

```bash
# Example query
curl -X POST http://localhost:9001/chat \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "query=Find me a restaurant near me serving chicken"
```

If Swiggy tools are available, the agent will use them!

---

## **Troubleshooting**

### **Error: "Connection refused on port 8003"**
- Check that Swiggy server is actually running
- Verify the port number matches
- Check for error messages in Swiggy terminal

### **Error: "Tool not found"**
- Tool exists but server isn't connected
- Check port configuration
- Restart all servers

### **How to see what tools are available?**
When you run the FastAPI server, check the console output:
```
[MCP] ✓ Connected to http://127.0.0.1:8000/sse - Retrieved X tools
[MCP] ✓ Connected to http://127.0.0.1:8002/sse - Retrieved 4 tools
[MCP] ✓ Connected to http://127.0.0.1:8003/sse - Retrieved Y tools
[MCP] Total tools available: X+4+Y
```

---

## **Next Steps**

1. **Start simple** - Use Mock server first to understand how it works
2. **Then add Swiggy** - Follow the setup steps above
3. **Integrate other servers** - Same pattern for any MCP server
4. **Build your own** - Create custom tools for your needs!

Happy learning! 🚀
