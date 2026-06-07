
from langchain_mcp_adapters.client  import MultiServerMCPClient
import asyncio

async def main():
    #creating an instance of the MultiServerMCPClient
    client=MultiServerMCPClient(
    
    #Community MCP server config(JSON)
    #command is uvx and it installs it for us instead of python in venv
    {
        "agentic-terminal":{
            "transport":"stdio",
            "command":"uvx",
            "args": [agentic-terminal-2026agentic-terminal"]#tool name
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
    