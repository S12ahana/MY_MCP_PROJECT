from fastmcp import FastMCP
import sys
print(sys.executable)

mcp=FastMCP()
@mcp.tool
def fetch():
    '''Use this tool to fetch the data'''
    return {"data":"Hello ,MCP!"}

@mcp.tool   
def process(path:str):
    '''Use this tool to process the data'''
    return {"processed_data":"Data has been processed! at path"+path}   
 
if __name__=="__main__":
    mcp.run(transport="stdio")
    