
import asyncio
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def main():

    # STEP 1: Configure the MCP server
    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "mcp_server.server"]
    )

    # STEP 2: Connect to the MCP server
    async with stdio_client(server_params) as (read, write):

        # STEP 3: Create MCP client session
        async with ClientSession(read, write) as session:

            # STEP 4: Initialize connection
            await session.initialize()

            print("\nConnected to HR MCP Server!")

            # STEP 5: Discover available tools
            tools = await session.list_tools()

            print("\nAvailable Tools:")
            for tool in tools.tools:
                print("-", tool.name)

            # STEP 6: Discover available resources
            resources = await session.list_resources()

            print("\nAvailable Resources:")
            for resource in resources.resources:
                print("-", resource.uri)

            # STEP 7: Discover available prompts
            prompts = await session.list_prompts()

            print("\nAvailable Prompts:")
            for prompt in prompts.prompts:
                print("-", prompt.name)

            # STEP 8: Execute HR policy tool
            result = await session.call_tool(
                "ask_hr_policy",
                arguments={
                    "question": "How many casual leave days do employees receive?"
                }
            )

            print("\nHR Policy Answer:")

            # STEP 9: Display tool response
            for item in result.content:
                if hasattr(item, "text"):
                    print(item.text)

            # STEP 10: Check whether tool execution failed
            if result.is_error:
                 print("\nTool execution failed!")


if __name__ == "__main__":
    asyncio.run(main())
