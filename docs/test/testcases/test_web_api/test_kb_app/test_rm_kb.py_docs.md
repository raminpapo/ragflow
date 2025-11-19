# File Documentation: test_rm_kb.py

## File Metadata
- **Path**: `test/testcases/test_web_api/test_kb_app/test_rm_kb.py`
- **Type**: Python Source Code
- **Size**: 2,045 bytes (2.00 KB)
- **Lines**: 62
- **Words**: 226
- **Characters**: 2,045
- **Last Modified**: 2025-11-19T02:13:24.017579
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

import pytest
from common import (
    list_kbs,
    rm_kb,
)
from configs import INVALID_API_TOKEN
from libs.auth import RAGFlowWebApiAuth


class TestAuthorization:
    @pytest.mark.p1
    @pytest.mark.parametrize(
        "invalid_auth, expected_code, expected_message",
        [
            (None, 401, "<Unauthorized '401: Unauthorized'>"),
            (RAGFlowWebApiAuth(INVALID_API_TOKEN), 401, "<Unauthorized '401: Unauthorized'>"),
        ],
    )
    def test_auth_invalid(self, invalid_auth, expected_code, expected_message):
        res = rm_kb(invalid_auth)
        assert res["code"] == expected_code, res
        assert res["message"] == expected_message, res


class TestDatasetsDelete:
    @pytest.mark.p1
    def test_kb_id(self, WebApiAuth, add_datasets_func):
        kb_ids = add_datasets_func
        payload = {"kb_id": kb_ids[0]}
        res = rm_kb(WebApiAuth, payload)
        assert res["code"] == 0, res

        res = list_kbs(WebApiAuth)
        assert len(res["data"]["kbs"]) == 2, res

    @pytest.mark.p2
    @pytest.mark.usefixtures("add_dataset_func")
    def test_id_wrong_uuid(self, WebApiAuth):
        payload = {"kb_id": "d94a8dc02c9711f0930f7fbc369eab6d"}
        res = rm_kb(WebApiAuth, payload)
        assert res["code"] == 109, res
        assert "No authorization." in res["message"], res

        res = list_kbs(WebApiAuth)
        assert len(res["data"]["kbs"]) == 1, res

```

## High-Level Overview

This is a Python Source Code located at `test/testcases/test_web_api/test_kb_app/test_rm_kb.py`.

Contains 2 class(es) and 3 function(s)/method(s).

## Structure Analysis

**Classes** (2): TestAuthorization, TestDatasetsDelete
**Top-level Functions** (3): test_auth_invalid, test_kb_id, test_id_wrong_uuid

## Detailed Component Breakdown

### Class: `TestAuthorization`

Methods (1): test_auth_invalid

### Class: `TestDatasetsDelete`

Methods (2): test_kb_id, test_id_wrong_uuid


## Dependencies & Imports

- `common`
- `configs`
- `libs.auth`
- `pytest`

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

- Type: Test file

## Testing

This appears to be a test file with approximately 3 test case(s).

## Keywords Extracted

11 keywords identified. See [test_rm_kb.py_kw.md](./test_rm_kb.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.525786*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
