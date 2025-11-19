# File Documentation: file_utils.py

## File Metadata
- **Path**: `common/file_utils.py`
- **Type**: Python Source Code
- **Size**: 1,229 bytes (1.20 KB)
- **Lines**: 40
- **Words**: 162
- **Characters**: 1,229
- **Last Modified**: 2025-11-19T02:13:23.753577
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

import os

PROJECT_BASE = os.getenv("RAG_PROJECT_BASE") or os.getenv("RAG_DEPLOY_BASE")

def get_project_base_directory(*args):
    global PROJECT_BASE
    if PROJECT_BASE is None:
        PROJECT_BASE = os.path.abspath(
            os.path.join(
                os.path.dirname(os.path.realpath(__file__)),
                os.pardir,
            )
        )

    if args:
        return os.path.join(PROJECT_BASE, *args)
    return PROJECT_BASE

def traversal_files(base):
    for root, ds, fs in os.walk(base):
        for f in fs:
            fullname = os.path.join(root, f)
            yield fullname

```

## High-Level Overview

This is a Python Source Code located at `common/file_utils.py`.

## Structure Analysis

**Top-level Functions** (2): get_project_base_directory, traversal_files

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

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

- Potential test files: `common/file_utils_test.py`, `common/file_utils.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [file_utils.py_kw.md](./file_utils.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.847453*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
