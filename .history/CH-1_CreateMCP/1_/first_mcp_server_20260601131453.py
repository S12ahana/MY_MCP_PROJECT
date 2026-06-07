from fastmcp import FastMCP

mcp=FastMCP()
@mcp.tool
def fetch():
    '''Use this '''
    
def process():
    '''Use this tool to process the data'''
    return {"processed_data":"Data has been processed!"}    