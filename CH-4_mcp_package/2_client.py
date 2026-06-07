
from langchain_mcp_adapters.client  import MultiServerMCPClient
import asyncio

async def main():
    #creating an instance of the MultiServerMCPClient
    client=MultiServerMCPClient(
    
    #Community MCP server config(JSON)
    #command is uvx and it installs it for us instead of python in venv
    {
  "agentic-terminal": {
    "transport": "stdio",
    "command": "uvx",
    "args": [
      "--from",
      "agentic-terminal-2026",
      "agentic-terminal.exe"
    ]
  }
}
    )
    #to get the no of tools
    tools=await client.get_tools()
    print("Available tools:",len(tools))
    
    #Tool names
    for tool in tools:
        print("Available tools:",tool.name)
        
 
            
if __name__=="__main__":
    asyncio.run(main())                
    