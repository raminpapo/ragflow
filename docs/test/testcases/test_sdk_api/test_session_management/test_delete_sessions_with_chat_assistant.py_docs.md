# File Documentation: test_delete_sessions_with_chat_assistant.py

## File Metadata
- **Path**: `test/testcases/test_sdk_api/test_session_management/test_delete_sessions_with_chat_assistant.py`
- **Type**: Python Source Code
- **Size**: 4,762 bytes (4.65 KB)
- **Lines**: 109
- **Words**: 469
- **Characters**: 4,762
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

from concurrent.futures import ThreadPoolExecutor, as_completed

import pytest
from common import batch_add_sessions_with_chat_assistant


class TestSessionWithChatAssistantDelete:
    @pytest.mark.parametrize(
        "payload",
        [
            pytest.param(lambda r: {"ids": ["invalid_id"] + r}, marks=pytest.mark.p3),
            pytest.param(lambda r: {"ids": r[:1] + ["invalid_id"] + r[1:5]}, marks=pytest.mark.p1),
            pytest.param(lambda r: {"ids": r + ["invalid_id"]}, marks=pytest.mark.p3),
        ],
    )
    def test_delete_partial_invalid_id(self, add_sessions_with_chat_assistant_func, payload):
        chat_assistant, sessions = add_sessions_with_chat_assistant_func
        if callable(payload):
            payload = payload([session.id for session in sessions])

        chat_assistant.delete_sessions(**payload)

        sessions = chat_assistant.list_sessions()
        assert len(sessions) == 0

    @pytest.mark.p3
    def test_repeated_deletion(self, add_sessions_with_chat_assistant_func):
        chat_assistant, sessions = add_sessions_with_chat_assistant_func
        session_ids = {"ids": [session.id for session in sessions]}

        chat_assistant.delete_sessions(**session_ids)

        with pytest.raises(Exception) as excinfo:
            chat_assistant.delete_sessions(**session_ids)
        assert "The chat doesn't own the session" in str(excinfo.value)

    @pytest.mark.p3
    def test_duplicate_deletion(self, add_sessions_with_chat_assistant_func):
        chat_assistant, sessions = add_sessions_with_chat_assistant_func
        session_ids = {"ids": [session.id for session in sessions] * 2}
        chat_assistant.delete_sessions(**session_ids)
        sessions = chat_assistant.list_sessions()
        assert len(sessions) == 0

    @pytest.mark.p3
    def test_concurrent_deletion(self, add_chat_assistants):
        count = 100
        _, _, chat_assistants = add_chat_assistants
        chat_assistant = chat_assistants[0]
        sessions = batch_add_sessions_with_chat_assistant(chat_assistant, count)

        with ThreadPoolExecutor(max_workers=5) as executor:
            futures = [executor.submit(chat_assistant.delete_sessions, ids=[sessions[i].id]) for i in range(count)]
        responses = list(as_completed(futures))
        assert len(responses) == count, responses

    @pytest.mark.p3
    def test_delete_1k(self, add_chat_assistants):
        count = 1_000
        _, _, chat_assistants = add_chat_assistants
        chat_assistant = chat_assistants[0]
        ssessions = batch_add_sessions_with_chat_assistant(chat_assistant, count)
        chat_assistant.delete_sessions(ids=[ssession.id for ssession in ssessions])

        sessions = chat_assistant.list_sessions()
        assert len(sessions) == 0

    @pytest.mark.parametrize(
        "payload, expected_message, remaining",
        [
            pytest.param(None, """TypeError("argument of type \'NoneType\' is not iterable")""", 0, marks=pytest.mark.skip),
            pytest.param({"ids": ["invalid_id"]}, "The chat doesn't own the session invalid_id", 5, marks=pytest.mark.p3),
            pytest.param("not json", """AttributeError("\'str\' object has no attribute \'get\'")""", 5, marks=pytest.mark.skip),
            pytest.param(lambda r: {"ids": r[:1]}, "", 4, marks=pytest.mark.p3),
            pytest.param(lambda r: {"ids": r}, "", 0, marks=pytest.mark.p1),
            pytest.param({"ids": []}, "", 0, marks=pytest.mark.p3),
        ],
    )
    def test_basic_scenarios(self, add_sessions_with_chat_assistant_func, payload, expected_message, remaining):
        chat_assistant, sessions = add_sessions_with_chat_assistant_func
        if callable(payload):
            payload = payload([session.id for session in sessions])

        if expected_message:
            with pytest.raises(Exception) as excinfo:
                chat_assistant.delete_sessions(**payload)
            assert expected_message in str(excinfo.value)
        else:
            chat_assistant.delete_sessions(**payload)

        sessions = chat_assistant.list_sessions()
        assert len(sessions) == remaining

```

## High-Level Overview

This is a Python Source Code located at `test/testcases/test_sdk_api/test_session_management/test_delete_sessions_with_chat_assistant.py`.

Contains 1 class(es) and 6 function(s)/method(s).

## Structure Analysis

**Classes** (1): TestSessionWithChatAssistantDelete
**Top-level Functions** (6): test_delete_partial_invalid_id, test_repeated_deletion, test_duplicate_deletion, test_concurrent_deletion, test_delete_1k, test_basic_scenarios

## Detailed Component Breakdown

### Class: `TestSessionWithChatAssistantDelete`

Methods (6): test_delete_partial_invalid_id, test_repeated_deletion, test_duplicate_deletion, test_concurrent_deletion, test_delete_1k, test_basic_scenarios


## Dependencies & Imports

- `common`
- `concurrent.futures`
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

This appears to be a test file with approximately 7 test case(s).

## Keywords Extracted

15 keywords identified. See [test_delete_sessions_with_chat_assistant.py_kw.md](./test_delete_sessions_with_chat_assistant.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.432318*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
