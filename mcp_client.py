# MCP客户端，调用自定义MCP服务
import asyncio
import json

async def client():
    print("=== MCP 客户端 ===")
    print("可用工具：get_desktop_files, calculator, sys_info")
    print("请先启动：python mcp_server.py")

if __name__ == "__main__":
    asyncio.run(client())