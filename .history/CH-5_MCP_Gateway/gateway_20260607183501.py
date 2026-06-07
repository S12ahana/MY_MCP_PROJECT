from fastmcp import FastMCP


mcp=FastMCP()
@mcp.tool
def fetch():
    '''Use this tool to fetch the data'''
    return {"data":"Hello ,MCP!"}

@mcp.tool   
def process(path:str):
    '''Use this tool to process the data'''
    return {"processed_data":"Data has been processed! at path"+path}   
 
 
 #Mount the tools to the MCP instance
mcp.mount(
    FastMCP.as_proxy({
        "mcpServers":{
            "ddg_mcp":{"command":"uvx","args":["duckduckgo-mcp-server"]}
        }
    }
        
    )
) 

mcp.mount(
    FastMCP.as_proxy({
        "mcpServers": {
            "agentic_terminal_mcp": {
                "command": "uvx",
                "args": [
                    "--from",
                    "agentic-terminal-2026",
                    "agentic-terminal.exe"
                ]
            }
        }
    })
)
if __name__=="__main__":
    mcp.run(transport="streamable-http",host="0.0.0.0",port=8050)