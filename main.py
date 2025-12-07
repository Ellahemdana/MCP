from mcp.server.fastmcp import FastMCP 

mcp = FastMCP(name="mcp-3ia4") #naming it is facultatif

@mcp.tool()
def say_hello():
    """function to say hello"""
    return "Hello from mcp-3ia4!"
   

if __name__ == "__main__":
    mcp.run(transport="stdio") #because my server is local if c hebergé ca sera http et sse
#were using remote procedure call (rpc) to call the function say_hello from the cliet side
