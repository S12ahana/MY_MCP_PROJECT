
from langchain_mcp_adapters.client  import MultiServerMCPClient
import asyncio


{
    "mcpServers": {
        "ddg-search": {
            "command": "uvx",
            "args":
        }
    }
}



async def main():
    #creating an instance of the MultiServerMCPClient
    client=MultiServerMCPClient(
    
    #MCP server config(JSON)
    
    {
        "data_fetch_mcp_stdio":{
            "transport":"stdio",
            "command":"uvx",
            "args": ["duckduckgo-mcp-server"]
        }
    }
    )
    tools=await client.get_tools()
    print("Available tools:",tools)
            
if __name__=="__main__":
    asyncio.run(main())                
    