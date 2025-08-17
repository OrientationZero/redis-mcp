import importlib
import pkgutil
from mcp.server.fastmcp import FastMCP
from contextlib import asynccontextmanager
from collections.abc import AsyncIterator
from dataclasses import dataclass
from src.common.connection import redis_manager
import redis.asyncio as redis


def load_tools():
    import src.tools as tools_pkg
    for _, module_name, _ in pkgutil.iter_modules(tools_pkg.__path__):
        print(f"Loading tool {module_name}")
        importlib.import_module(f"src.tools.{module_name}")


@dataclass
class AppContext:
    """Application context with typed dependencies."""

    db: redis.Redis


@asynccontextmanager
async def app_lifespan(server: FastMCP) -> AsyncIterator[AppContext]:
    """Manage application lifecycle with type-safe context."""
    # Initialize on startup
    load_tools()
    await redis_manager.connect()
    try:
        yield AppContext(db=redis_manager.redis_client)
    finally:
        # Cleanup on shutdown
        await redis_manager.disconnect()

# Initialize FastMCP server
mcp = FastMCP("Redis MCP Server", lifespan=app_lifespan)
