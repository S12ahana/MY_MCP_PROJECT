
from langchain_mcp_adapters.client  import MultiServerMCPClient
import asyncio

async def main():
    #creating an instance of the MultiServerMCPClient
    client=MultiServerMCPClient(
    
    #Community MCP server config(JSON)
    #command is uvx and it installs it for us instead of python in venv
    {
        "data_fetch_mcp_stdio":{
            "transport":"stdio",
            "command":"uvx",
            "args": ["duckduckgo-mcp-server"]#tool name
        }
    }
    )
    #to get the no of tools
    tools=await client.get_tools()
    print("Available tools:",len(tools))
    
    #Tool names
    for tool in tools:
        print("Available tools:",tool.name)CH-4_PYPI_MCP
        
    #Using the tool    
    fetch_tool=tools[0]
    result=await fetch_tool.ainvoke({"query":"what is the capital of france?"})
    print("tool result:",result)    
            
if __name__=="__main__":
    asyncio.run(main())                
    