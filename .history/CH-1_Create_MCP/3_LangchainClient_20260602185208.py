from langchain_mcp_adapters.client  import MultiServerMCPClient
import asyncio

async def main():
    client=MultiServerMCPClient()
    
    #MCP server config
    
    {
        "data_fetch_mcp_stdio":{
            "transport":r"C:\Users\sahan\OneDrive\Desktop\my_mcp_project\.venv\Scripts\python.exe",
            "command":"python",
            "args":
        }
    }