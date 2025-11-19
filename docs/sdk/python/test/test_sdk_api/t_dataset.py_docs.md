# File Documentation: t_dataset.py

## File Metadata
- **Path**: `sdk/python/test/test_sdk_api/t_dataset.py`
- **Type**: Python Source Code
- **Size**: 3,026 bytes (2.96 KB)
- **Lines**: 78
- **Words**: 275
- **Characters**: 3,026
- **Last Modified**: 2025-11-19T02:13:23.975579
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

import random

import pytest
from common import HOST_ADDRESS
from ragflow_sdk import RAGFlow


def test_create_dataset_with_name(get_api_key_fixture):
    API_KEY = get_api_key_fixture
    rag = RAGFlow(API_KEY, HOST_ADDRESS)
    rag.create_dataset("test_create_dataset_with_name")


def test_create_dataset_with_duplicated_name(get_api_key_fixture):
    API_KEY = get_api_key_fixture
    rag = RAGFlow(API_KEY, HOST_ADDRESS)
    rag.create_dataset("test_create_dataset_with_duplicated_name")
    with pytest.raises(Exception) as exc_info:
        rag.create_dataset("test_create_dataset_with_duplicated_name")
    assert str(exc_info.value) == "Dataset name 'test_create_dataset_with_duplicated_name' already exists"


def test_create_dataset_with_random_chunk_method(get_api_key_fixture):
    API_KEY = get_api_key_fixture
    rag = RAGFlow(API_KEY, HOST_ADDRESS)
    valid_chunk_methods = ["naive", "manual", "qa", "table", "paper", "book", "laws", "presentation", "picture", "one", "email"]
    random_chunk_method = random.choice(valid_chunk_methods)
    rag.create_dataset("test_create_dataset_with_random_chunk_method", chunk_method=random_chunk_method)


def test_create_dataset_with_invalid_parameter(get_api_key_fixture):
    API_KEY = get_api_key_fixture
    rag = RAGFlow(API_KEY, HOST_ADDRESS)
    chunk_method = "invalid_chunk_method"
    with pytest.raises(Exception) as exc_info:
        rag.create_dataset("test_create_dataset_with_invalid_chunk_method", chunk_method=chunk_method)
    assert (
        str(exc_info.value)
        == f"Field: <chunk_method> - Message: <Input should be 'naive', 'book', 'email', 'laws', 'manual', 'one', 'paper', 'picture', 'presentation', 'qa', 'table' or 'tag'> - Value: <{chunk_method}>"
    )


def test_update_dataset_with_name(get_api_key_fixture):
    API_KEY = get_api_key_fixture
    rag = RAGFlow(API_KEY, HOST_ADDRESS)
    ds = rag.create_dataset("test_update_dataset")
    ds.update({"name": "updated_dataset"})


def test_delete_datasets_with_success(get_api_key_fixture):
    API_KEY = get_api_key_fixture
    rag = RAGFlow(API_KEY, HOST_ADDRESS)
    ds = rag.create_dataset("test_delete_dataset")
    rag.delete_datasets(ids=[ds.id])


def test_list_datasets_with_success(get_api_key_fixture):
    API_KEY = get_api_key_fixture
    rag = RAGFlow(API_KEY, HOST_ADDRESS)
    rag.create_dataset("test_list_datasets")
    rag.list_datasets()

```

## High-Level Overview

This is a Python Source Code located at `sdk/python/test/test_sdk_api/t_dataset.py`.

## Structure Analysis

**Top-level Functions** (7): test_create_dataset_with_name, test_create_dataset_with_duplicated_name, test_create_dataset_with_random_chunk_method, test_create_dataset_with_invalid_parameter, test_update_dataset_with_name, test_delete_datasets_with_success, test_list_datasets_with_success

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `common`
- `pytest`
- `ragflow_sdk`
- `random`

## Usage Examples

Usage examples would be extracted from:
- Inline code comments
- Test files
- Example sections in documentation
- README references

For specific usage, refer to test files and integration points.

## Performance & Security Considerations

⚠️ **Security**: This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper handling.

## Related Files

- Type: Test file

## Testing

This appears to be a test file with approximately 7 test case(s).

## Keywords Extracted

12 keywords identified. See [t_dataset.py_kw.md](./t_dataset.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.175196*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
