from fastmcp import FastMCP


mcp=FastMCP()
@mcp.tool()

async def fetch_http():
    '''Use this tool to fetch the data'''
    return {"data":"Hello ,MCP!"}

@mcp.tool()  
async def process_http(path:str):
    '''Use this tool to process the data'''
    return {"processed_data":"Data has been processed! at path"+path}   
 
if __name__=="__main__":
    # Run the MCP server using HHTP Transport
    mcp.run(transport="streamable-http",host="0.0.0.0",port=8050)
    