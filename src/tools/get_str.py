from src.common.server import mcp
from mcp.server.fastmcp import Context
from mcp.server.session import ServerSession
from src.common.server import AppContext
@mcp.tool()
async def get(key:str,ctx: Context[ServerSession, AppContext]) -> str:
    """Tool that uses initialized resources."""
    db = ctx.request_context.lifespan_context.db
    value = await db.get(key)
    return value
