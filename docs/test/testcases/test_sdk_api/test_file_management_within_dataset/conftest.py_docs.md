# File Documentation: conftest.py

## File Metadata
- **Path**: `test/testcases/test_sdk_api/test_file_management_within_dataset/conftest.py`
- **Type**: Python Source Code
- **Size**: 1,890 bytes (1.85 KB)
- **Lines**: 58
- **Words**: 211
- **Characters**: 1,890
- **Last Modified**: 2025-11-19T02:13:24.003579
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
from common import bulk_upload_documents
from pytest import FixtureRequest
from ragflow_sdk import DataSet, Document


@pytest.fixture(scope="function")
def add_document_func(request: FixtureRequest, add_dataset: DataSet, ragflow_tmp_dir) -> tuple[DataSet, Document]:
    dataset = add_dataset
    documents = bulk_upload_documents(dataset, 1, ragflow_tmp_dir)

    def cleanup():
        dataset.delete_documents(ids=None)

    request.addfinalizer(cleanup)
    return dataset, documents[0]


@pytest.fixture(scope="class")
def add_documents(request: FixtureRequest, add_dataset: DataSet, ragflow_tmp_dir) -> tuple[DataSet, list[Document]]:
    dataset = add_dataset
    documents = bulk_upload_documents(dataset, 5, ragflow_tmp_dir)

    def cleanup():
        dataset.delete_documents(ids=None)

    request.addfinalizer(cleanup)
    return dataset, documents


@pytest.fixture(scope="function")
def add_documents_func(request: FixtureRequest, add_dataset_func: DataSet, ragflow_tmp_dir) -> tuple[DataSet, list[Document]]:
    dataset = add_dataset_func
    documents = bulk_upload_documents(dataset, 3, ragflow_tmp_dir)

    def cleanup():
        dataset.delete_documents(ids=None)

    request.addfinalizer(cleanup)
    return dataset, documents

```

## High-Level Overview

This is a Python Source Code located at `test/testcases/test_sdk_api/test_file_management_within_dataset/conftest.py`.

## Structure Analysis

**Top-level Functions** (6): add_document_func, cleanup, add_documents, cleanup, add_documents_func, cleanup

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `common`
- `pytest`
- `ragflow_sdk`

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

10 keywords identified. See [conftest.py_kw.md](./conftest.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.401049*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
