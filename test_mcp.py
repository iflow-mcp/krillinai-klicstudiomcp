#!/usr/bin/env python3
import sys
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def main():
    # 配置 stdio 连接参数
    server_params = StdioServerParameters(
        command="/app/auto-mcp-upload/.venv/bin/iflow-mcp_krillinai-klicstudio-mcp-server",
        args=["--mcp-transport", "stdio"],
    )

    print("正在连接MCP服务器...")

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            # 初始化
            print("发送initialize请求...")
            await session.initialize()
            print("✅ 初始化成功!")

            # 获取工具列表
            print("\n获取工具列表...")
            response = await session.list_tools()
            print(f"✅ 发现 {len(response.tools)} 个工具:")
            for tool in response.tools:
                print(f"  - {tool.name}: {tool.description}")

            print("\n✅ 所有测试通过!")

if __name__ == "__main__":
    asyncio.run(main())