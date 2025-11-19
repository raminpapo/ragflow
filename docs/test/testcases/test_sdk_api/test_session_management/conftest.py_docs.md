# File Documentation: conftest.py

## File Metadata
- **Path**: `test/testcases/test_sdk_api/test_session_management/conftest.py`
- **Type**: Python Source Code
- **Size**: 1,899 bytes (1.85 KB)
- **Lines**: 50
- **Words**: 203
- **Characters**: 1,899
- **Last Modified**: 2025-11-19T02:13:24.007579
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
from common import batch_add_sessions_with_chat_assistant
from pytest import FixtureRequest
from ragflow_sdk import Chat, DataSet, Document, Session


@pytest.fixture(scope="class")
def add_sessions_with_chat_assistant(request: FixtureRequest, add_chat_assistants: tuple[DataSet, Document, list[Chat]]) -> tuple[Chat, list[Session]]:
    def cleanup():
        for chat_assistant in chat_assistants:
            try:
                chat_assistant.delete_sessions(ids=None)
            except Exception:
                pass

    request.addfinalizer(cleanup)

    _, _, chat_assistants = add_chat_assistants
    return chat_assistants[0], batch_add_sessions_with_chat_assistant(chat_assistants[0], 5)


@pytest.fixture(scope="function")
def add_sessions_with_chat_assistant_func(request: FixtureRequest, add_chat_assistants: tuple[DataSet, Document, list[Chat]]) -> tuple[Chat, list[Session]]:
    def cleanup():
        for chat_assistant in chat_assistants:
            try:
                chat_assistant.delete_sessions(ids=None)
            except Exception:
                pass

    request.addfinalizer(cleanup)

    _, _, chat_assistants = add_chat_assistants
    return chat_assistants[0], batch_add_sessions_with_chat_assistant(chat_assistants[0], 5)

```

## High-Level Overview

This is a Python Source Code located at `test/testcases/test_sdk_api/test_session_management/conftest.py`.

## Structure Analysis

**Top-level Functions** (4): add_sessions_with_chat_assistant, cleanup, add_sessions_with_chat_assistant_func, cleanup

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

9 keywords identified. See [conftest.py_kw.md](./conftest.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.427408*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
