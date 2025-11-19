# File Documentation: auth.py

## File Metadata
- **Path**: `test/testcases/libs/auth.py`
- **Type**: Python Source Code
- **Size**: 1,050 bytes (1.03 KB)
- **Lines**: 35
- **Words**: 143
- **Characters**: 1,050
- **Last Modified**: 2025-11-19T02:13:23.984579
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
        r.headers["Authorization"] = f"Bearer {self._token}"
        return r


class RAGFlowWebApiAuth(AuthBase):
    def __init__(self, token):
        self._token = token

    def __call__(self, r):
        r.headers["Authorization"] = self._token
        return r

```

## High-Level Overview

This is a Python Source Code located at `test/testcases/libs/auth.py`.

Contains 2 class(es) and 4 function(s)/method(s).

## Structure Analysis

**Classes** (2): RAGFlowHttpApiAuth, RAGFlowWebApiAuth
**Top-level Functions** (4): __init__, __call__, __init__, __call__

## Detailed Component Breakdown

### Class: `RAGFlowHttpApiAuth`

Methods (2): __init__, __call__

### Class: `RAGFlowWebApiAuth`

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

- Potential test files: `test/testcases/libs/auth_test.py`, `test/testcases/libs/auth.test.py`

## Testing

This appears to be a test file with approximately 0 test case(s).

## Keywords Extracted

7 keywords identified. See [auth.py_kw.md](./auth.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.213547*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
