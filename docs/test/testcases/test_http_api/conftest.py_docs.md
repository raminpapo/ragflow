# File Documentation: conftest.py

## File Metadata
- **Path**: `test/testcases/test_http_api/conftest.py`
- **Type**: Python Source Code
- **Size**: 5,013 bytes (4.90 KB)
- **Lines**: 165
- **Words**: 456
- **Characters**: 5,013
- **Last Modified**: 2025-11-19T02:13:23.986579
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
from time import sleep

import pytest
from common import (
    batch_add_chunks,
    batch_create_chat_assistants,
    batch_create_datasets,
    bulk_upload_documents,
    delete_chat_assistants,
    delete_datasets,
    delete_session_with_chat_assistants,
    list_documents,
    parse_documents,
)
from libs.auth import RAGFlowHttpApiAuth
from utils import wait_for
from utils.file_utils import (
    create_docx_file,
    create_eml_file,
    create_excel_file,
    create_html_file,
    create_image_file,
    create_json_file,
    create_md_file,
    create_pdf_file,
    create_ppt_file,
    create_txt_file,
)


@wait_for(30, 1, "Document parsing timeout")
def condition(_auth, _dataset_id):
    res = list_documents(_auth, _dataset_id)
    for doc in res["data"]["docs"]:
        if doc["run"] != "DONE":
            return False
    return True


@pytest.fixture
def generate_test_files(request, tmp_path):
    file_creators = {
        "docx": (tmp_path / "ragflow_test.docx", create_docx_file),
        "excel": (tmp_path / "ragflow_test.xlsx", create_excel_file),
        "ppt": (tmp_path / "ragflow_test.pptx", create_ppt_file),
        "image": (tmp_path / "ragflow_test.png", create_image_file),
        "pdf": (tmp_path / "ragflow_test.pdf", create_pdf_file),
        "txt": (tmp_path / "ragflow_test.txt", create_txt_file),
        "md": (tmp_path / "ragflow_test.md", create_md_file),
        "json": (tmp_path / "ragflow_test.json", create_json_file),
        "eml": (tmp_path / "ragflow_test.eml", create_eml_file),
        "html": (tmp_path / "ragflow_test.html", create_html_file),
    }

    files = {}
    for file_type, (file_path, creator_func) in file_creators.items():
        if request.param in ["", file_type]:
            creator_func(file_path)
            files[file_type] = file_path
    return files


@pytest.fixture(scope="class")
def ragflow_tmp_dir(request, tmp_path_factory):
    class_name = request.cls.__name__
    return tmp_path_factory.mktemp(class_name)


@pytest.fixture(scope="session")
def HttpApiAuth(token):
    return RAGFlowHttpApiAuth(token)


@pytest.fixture(scope="function")
def clear_datasets(request, HttpApiAuth):
    def cleanup():
        delete_datasets(HttpApiAuth, {"ids": None})

    request.addfinalizer(cleanup)


@pytest.fixture(scope="function")
def clear_chat_assistants(request, HttpApiAuth):
    def cleanup():
        delete_chat_assistants(HttpApiAuth)

    request.addfinalizer(cleanup)


@pytest.fixture(scope="function")
def clear_session_with_chat_assistants(request, HttpApiAuth, add_chat_assistants):
    def cleanup():
        for chat_assistant_id in chat_assistant_ids:
            delete_session_with_chat_assistants(HttpApiAuth, chat_assistant_id)

    request.addfinalizer(cleanup)

    _, _, chat_assistant_ids = add_chat_assistants


@pytest.fixture(scope="class")
def add_dataset(request, HttpApiAuth):
    def cleanup():
        delete_datasets(HttpApiAuth, {"ids": None})

    request.addfinalizer(cleanup)

    dataset_ids = batch_create_datasets(HttpApiAuth, 1)
    return dataset_ids[0]


@pytest.fixture(scope="function")
def add_dataset_func(request, HttpApiAuth):
    def cleanup():
        delete_datasets(HttpApiAuth, {"ids": None})

    request.addfinalizer(cleanup)

    return batch_create_datasets(HttpApiAuth, 1)[0]


@pytest.fixture(scope="class")
def add_document(HttpApiAuth, add_dataset, ragflow_tmp_dir):
    dataset_id = add_dataset
    document_ids = bulk_upload_documents(HttpApiAuth, dataset_id, 1, ragflow_tmp_dir)
    return dataset_id, document_ids[0]


@pytest.fixture(scope="class")
def add_chunks(HttpApiAuth, add_document):
    dataset_id, document_id = add_document
    parse_documents(HttpApiAuth, dataset_id, {"document_ids": [document_id]})
    condition(HttpApiAuth, dataset_id)
    chunk_ids = batch_add_chunks(HttpApiAuth, dataset_id, document_id, 4)
    sleep(1)  # issues/6487
    return dataset_id, document_id, chunk_ids


@pytest.fixture(scope="class")
def add_chat_assistants(request, HttpApiAuth, add_document):
    def cleanup():
        delete_chat_assistants(HttpApiAuth)

    request.addfinalizer(cleanup)

    dataset_id, document_id = add_document
    parse_documents(HttpApiAuth, dataset_id, {"document_ids": [document_id]})
    condition(HttpApiAuth, dataset_id)
    return dataset_id, document_id, batch_create_chat_assistants(HttpApiAuth, 5)

```

## High-Level Overview

This is a Python Source Code located at `test/testcases/test_http_api/conftest.py`.

## Structure Analysis

**Top-level Functions** (18): condition, generate_test_files, ragflow_tmp_dir, HttpApiAuth, clear_datasets, cleanup, clear_chat_assistants, cleanup, clear_session_with_chat_assistants, cleanup, add_dataset, cleanup, add_dataset_func, cleanup, add_document, add_chunks, add_chat_assistants, cleanup

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `common`
- `libs.auth`
- `pytest`
- `time`
- `utils.file_utils`
- `utils`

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

20 keywords identified. See [conftest.py_kw.md](./conftest.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.219430*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
