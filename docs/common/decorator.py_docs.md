# File Documentation: decorator.py

## File Metadata
- **Path**: `common/decorator.py`
- **Type**: Python Source Code
- **Size**: 881 bytes (0.86 KB)
- **Lines**: 27
- **Words**: 125
- **Characters**: 881
- **Last Modified**: 2025-11-19T02:13:23.752576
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

def singleton(cls, *args, **kw):
    instances = {}

    def _singleton():
        key = str(cls) + str(os.getpid())
        if key not in instances:
            instances[key] = cls(*args, **kw)
        return instances[key]

    return _singleton
```

## High-Level Overview

This is a Python Source Code located at `common/decorator.py`.

## Structure Analysis

**Top-level Functions** (2): singleton, _singleton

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

- Potential test files: `common/decorator_test.py`, `common/decorator.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [decorator.py_kw.md](./decorator.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.844365*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
