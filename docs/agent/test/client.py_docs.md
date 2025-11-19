# File Documentation: client.py

## File Metadata
- **Path**: `agent/test/client.py`
- **Type**: Python Source Code
- **Size**: 1,902 bytes (1.86 KB)
- **Lines**: 47
- **Words**: 226
- **Characters**: 1,902
- **Last Modified**: 2025-11-19T02:13:23.706576
- **Extension**: `.py`

## Original Source

```python
#
#  Copyright 2024 The InfiniFlow Authors. All Rights Reserved.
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
import argparse
import os
from agent.canvas import Canvas
from common import settings

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    dsl_default_path = os.path.join(
        os.path.dirname(os.path.realpath(__file__)),
        "dsl_examples",
        "retrieval_and_generate.json",
    )
    parser.add_argument('-s', '--dsl', default=dsl_default_path, help="input dsl", action='store', required=True)
    parser.add_argument('-t', '--tenant_id', default=False, help="Tenant ID", action='store', required=True)
    parser.add_argument('-m', '--stream', default=False, help="Stream output", action='store_true', required=False)
    args = parser.parse_args()

    settings.init_settings()
    canvas = Canvas(open(args.dsl, "r").read(), args.tenant_id)
    if canvas.get_prologue():
        print(f"==================== Bot =====================\n>    {canvas.get_prologue()}", end='')
    query = ""
    while True:
        canvas.reset(True)
        query = input("\n==================== User =====================\n> ")
        ans = canvas.run(query=query)
        print("==================== Bot =====================\n>    ", end='')
        for ans in canvas.run(query=query):
            print(ans, end='\n', flush=True)

        print(canvas.path)

```

## High-Level Overview

This is a Python Source Code located at `agent/test/client.py`.

## Structure Analysis

Structure analysis not available for this file type.

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `agent.canvas`
- `argparse`
- `common`
- `os`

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

- Potential test files: `agent/test/client_test.py`, `agent/test/client.test.py`

## Testing

This appears to be a test file with approximately 0 test case(s).

## Keywords Extracted

6 keywords identified. See [client.py_kw.md](./client.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.341212*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
