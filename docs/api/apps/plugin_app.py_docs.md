# File Documentation: plugin_app.py

## File Metadata
- **Path**: `api/apps/plugin_app.py`
- **Type**: Python Source Code
- **Size**: 1,033 bytes (1.01 KB)
- **Lines**: 31
- **Words**: 138
- **Characters**: 1,033
- **Last Modified**: 2025-11-19T02:13:23.720576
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


from quart import Response
from api.apps import login_required
from api.utils.api_utils import get_json_result
from plugin import GlobalPluginManager


@manager.route('/llm_tools', methods=['GET'])  # noqa: F821
@login_required
def llm_tools() -> Response:
    tools = GlobalPluginManager.get_llm_tools()
    tools_metadata = [t.get_metadata() for t in tools]

    return get_json_result(data=tools_metadata)

```

## High-Level Overview

This is a Python Source Code located at `api/apps/plugin_app.py`.

## Structure Analysis

**Top-level Functions** (1): llm_tools

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `api.apps`
- `api.utils.api_utils`
- `plugin`
- `quart`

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

- Potential test files: `api/apps/plugin_app_test.py`, `api/apps/plugin_app.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [plugin_app.py_kw.md](./plugin_app.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.482772*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
