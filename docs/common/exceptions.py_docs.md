# File Documentation: exceptions.py

## File Metadata
- **Path**: `common/exceptions.py`
- **Type**: Python Source Code
- **Size**: 713 bytes (0.70 KB)
- **Lines**: 19
- **Words**: 104
- **Characters**: 713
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

class TaskCanceledException(Exception):
    def __init__(self, msg):
        self.msg = msg

```

## High-Level Overview

This is a Python Source Code located at `common/exceptions.py`.

Contains 1 class(es) and 1 function(s)/method(s).

## Structure Analysis

**Classes** (1): TaskCanceledException
**Top-level Functions** (1): __init__

## Detailed Component Breakdown

### Class: `TaskCanceledException`

Methods (1): __init__


## Dependencies & Imports

No dependencies detected.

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

- Potential test files: `common/exceptions_test.py`, `common/exceptions.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [exceptions.py_kw.md](./exceptions.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.845881*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
