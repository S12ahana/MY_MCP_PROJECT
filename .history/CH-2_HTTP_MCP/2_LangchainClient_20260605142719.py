from langchain_mcp_adapters.client  import MultiServerMCPClient
import asyncio


async def main():
    #creating an instance of the MultiServerMCPClient
    client=MultiServerMCPClient(
    
    #MCP server config(JSON)
    
    {
        "data_fetch_mcp_stdio":{
            "transport":"stdio",
            "command":r"C:\Users\sahan\OneDrive\Desktop\my_mcp_project\.venv\Scripts\python.exe",
            "args":[r"C:\Users\sahan\OneDrive\Desktop\my_mcp_project\CH-1_Create_MCP\1_first_mcp_server.py"]
        },
        "data_fetch_mcp_stdio":{
            "transport":"streamable-http",
            "url":"http://localhost:8050/mcp"
            "command":r"C:\Users\sahan\OneDrive\Desktop\my_mcp_project\.venv\Scripts\python.exe",
            "args":[r"C:\Users\sahan\OneDrive\Desktop\my_mcp_project\CH-1_Create_MCP\1_first_mcp_server.py"]
        }
    }
    )
    tools=await client.get_tools()
    print("Available tools:",tools)
            
if __name__=="__main__":
    asyncio.run(main())                
    