import click
import os


from src.common.server import mcp

@click.command()
@click.option("transport",  "--transport", default=None, help="Transport protocol to use")
@click.option("port", "--port", default=None, help="Port to listen on")
def cli(transport, port):
    # 设置transport配置
    if transport is None:
        transport = os.getenv("MCP_TRANSPORT", "stdio")

    # 设置port配置
    if port is  None:
        port = int(os.getenv("MCP_PORT", 8000))

    mcp.settings.port= port
    print(f"Starting server on port {port} using {transport} transport")
    mcp.run(transport=transport)


# 这个一定得写在src得上一级，因为会将该文件所在目录作为工作路径，然后去收缩文件，否则就会提示src不存在

# sse时，需要先uv run mcp dev开启proxy，然后un run python main.py 开启server，然后才能在dev tool中调用
if __name__ == '__main__':
    cli()