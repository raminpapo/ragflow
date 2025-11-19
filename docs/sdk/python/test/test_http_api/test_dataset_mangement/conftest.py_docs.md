# File Documentation: conftest.py

## File Metadata
- **Path**: `sdk/python/test/test_http_api/test_dataset_mangement/conftest.py`
- **Type**: Python Source Code
- **Size**: 1,198 bytes (1.17 KB)
- **Lines**: 40
- **Words**: 143
- **Characters**: 1,198
- **Last Modified**: 2025-11-19T02:13:23.966579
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
from common import batch_create_datasets, delete_datasets


@pytest.fixture(scope="class")
def add_datasets(get_http_api_auth, request):
    def cleanup():
        delete_datasets(get_http_api_auth, {"ids": None})

    request.addfinalizer(cleanup)

    return batch_create_datasets(get_http_api_auth, 5)


@pytest.fixture(scope="function")
def add_datasets_func(get_http_api_auth, request):
    def cleanup():
        delete_datasets(get_http_api_auth, {"ids": None})

    request.addfinalizer(cleanup)

    return batch_create_datasets(get_http_api_auth, 3)

```

## High-Level Overview

This is a Python Source Code located at `sdk/python/test/test_http_api/test_dataset_mangement/conftest.py`.

## Structure Analysis

**Top-level Functions** (4): add_datasets, cleanup, add_datasets_func, cleanup

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `common`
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

This appears to be a test file with approximately 0 test case(s).

## Keywords Extracted

6 keywords identified. See [conftest.py_kw.md](./conftest.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.090718*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
