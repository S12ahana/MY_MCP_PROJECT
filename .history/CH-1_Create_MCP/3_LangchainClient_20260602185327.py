from langchain_mcp_adapters.client  import MultiServerMCPClient
import asyncio

async def main():
    client=MultiServerMCPClient()
    
    #MCP server config
    
    {
        "data_fetch_mcp_stdio":{
            "transport":"stdio",
            "command":r"C:\Users\sahan\OneDrive\Desktop\my_mcp_project\.venv\Scripts\python.exe",
            "args":r""
        }
    }