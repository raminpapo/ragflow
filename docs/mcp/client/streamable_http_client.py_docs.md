# File Documentation: streamable_http_client.py

## File Metadata
- **Path**: `mcp/client/streamable_http_client.py`
- **Type**: Python Source Code
- **Size**: 1,438 bytes (1.40 KB)
- **Lines**: 37
- **Words**: 173
- **Characters**: 1,438
- **Last Modified**: 2025-11-19T02:13:23.827577
- **Extension**: `.py`

## Original Source

```python
#
#  Copyright 2025 The InfiniFlow Authors. All Rights Reserved.
#
#  Licensed under the Apache License, Version 2.0 (the "License");
#  you may not use this file except in compliance with the License.
#  You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
#  Unless required by applicable law or agreed to in writing, software
#  distributed under the License is distributed on an "AS IS" BASIS,
#  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#  See the License for the specific language governing permissions and
#  limitations under the License.
#
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client


async def main():
    try:
        async with streamablehttp_client("http://localhost:9382/mcp/") as (read_stream, write_stream, _):
            async with ClientSession(read_stream, write_stream) as session:
                await session.initialize()
                tools = await session.list_tools()
                print(f"{tools.tools=}")
                response = await session.call_tool(name="ragflow_retrieval", arguments={"dataset_ids": ["bc4177924a7a11f09eff238aa5c10c94"], "document_ids": [], "question": "How to install neovim?"})
                print(f"Tool response: {response.model_dump()}")
    except Exception as e:
        print(e)


if __name__ == "__main__":
    from anyio import run

    run(main)

```

## High-Level Overview

This is a Python Source Code located at `mcp/client/streamable_http_client.py`.

## Structure Analysis

Structure analysis not available for this file type.

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `anyio`
- `mcp.client.streamable_http`
- `mcp`

## Usage Examples

Usage examples would be extracted from:
- Inline code comments
- Test files
- Example sections in documentation
- README references

For specific usage, refer to test files and integration points.

## Performance & Security Considerations

No specific performance or security concerns detected in automated analysis.

## Related Files

- Potential test files: `mcp/client/streamable_http_client_test.py`, `mcp/client/streamable_http_client.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [streamable_http_client.py_kw.md](./streamable_http_client.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.553614*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
