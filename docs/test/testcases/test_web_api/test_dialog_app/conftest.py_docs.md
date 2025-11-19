# File Documentation: conftest.py

## File Metadata
- **Path**: `test/testcases/test_web_api/test_dialog_app/conftest.py`
- **Type**: Python Source Code
- **Size**: 1,558 bytes (1.52 KB)
- **Lines**: 51
- **Words**: 174
- **Characters**: 1,558
- **Last Modified**: 2025-11-19T02:13:24.011579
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
from common import batch_create_dialogs, delete_dialogs


@pytest.fixture(scope="function")
def add_dialog_func(request, WebApiAuth, add_dataset_func):
    def cleanup():
        delete_dialogs(WebApiAuth)

    request.addfinalizer(cleanup)

    dataset_id = add_dataset_func
    return dataset_id, batch_create_dialogs(WebApiAuth, 1, [dataset_id])[0]


@pytest.fixture(scope="class")
def add_dialogs(request, WebApiAuth, add_dataset):
    def cleanup():
        delete_dialogs(WebApiAuth)

    request.addfinalizer(cleanup)

    dataset_id = add_dataset
    return dataset_id, batch_create_dialogs(WebApiAuth, 5, [dataset_id])


@pytest.fixture(scope="function")
def add_dialogs_func(request, WebApiAuth, add_dataset_func):
    def cleanup():
        delete_dialogs(WebApiAuth)

    request.addfinalizer(cleanup)

    dataset_id = add_dataset_func
    return dataset_id, batch_create_dialogs(WebApiAuth, 5, [dataset_id])

```

## High-Level Overview

This is a Python Source Code located at `test/testcases/test_web_api/test_dialog_app/conftest.py`.

## Structure Analysis

**Top-level Functions** (6): add_dialog_func, cleanup, add_dialogs, cleanup, add_dialogs_func, cleanup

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

8 keywords identified. See [conftest.py_kw.md](./conftest.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.469470*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
