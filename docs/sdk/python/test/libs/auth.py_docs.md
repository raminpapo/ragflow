# File Documentation: auth.py

## File Metadata
- **Path**: `sdk/python/test/libs/auth.py`
- **Type**: Python Source Code
- **Size**: 860 bytes (0.84 KB)
- **Lines**: 26
- **Words**: 122
- **Characters**: 860
- **Last Modified**: 2025-11-19T02:13:23.958579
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
from requests.auth import AuthBase


class RAGFlowHttpApiAuth(AuthBase):
    def __init__(self, token):
        self._token = token

    def __call__(self, r):
        r.headers["Authorization"] = f'Bearer {self._token}'
        return r

```

## High-Level Overview

This is a Python Source Code located at `sdk/python/test/libs/auth.py`.

Contains 1 class(es) and 2 function(s)/method(s).

## Structure Analysis

**Classes** (1): RAGFlowHttpApiAuth
**Top-level Functions** (2): __init__, __call__

## Detailed Component Breakdown

### Class: `RAGFlowHttpApiAuth`

Methods (2): __init__, __call__


## Dependencies & Imports

- `requests.auth`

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

- Potential test files: `sdk/python/test/libs/auth_test.py`, `sdk/python/test/libs/auth.test.py`

## Testing

This appears to be a test file with approximately 0 test case(s).

## Keywords Extracted

6 keywords identified. See [auth.py_kw.md](./auth.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.020382*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
