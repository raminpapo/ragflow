# File Documentation: test_delete_dialogs.py

## File Metadata
- **Path**: `test/testcases/test_web_api/test_dialog_app/test_delete_dialogs.py`
- **Type**: Python Source Code
- **Size**: 7,774 bytes (7.59 KB)
- **Lines**: 205
- **Words**: 773
- **Characters**: 7,762
- **Last Modified**: 2025-11-19T02:13:24.012579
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
from common import batch_create_dialogs, create_dialog, delete_dialog, list_dialogs
from configs import INVALID_API_TOKEN
from libs.auth import RAGFlowWebApiAuth


@pytest.mark.usefixtures("clear_dialogs")
class TestAuthorization:
    @pytest.mark.p1
    @pytest.mark.parametrize(
        "invalid_auth, expected_code, expected_message",
        [
            (None, 401, "<Unauthorized '401: Unauthorized'>"),
            (RAGFlowWebApiAuth(INVALID_API_TOKEN), 401, "<Unauthorized '401: Unauthorized'>"),
        ],
        ids=["empty_auth", "invalid_api_token"],
    )
    def test_auth_invalid(self, invalid_auth, expected_code, expected_message, add_dialog_func):
        _, dialog_id = add_dialog_func
        payload = {"dialog_ids": [dialog_id]}
        res = delete_dialog(invalid_auth, payload)
        assert res["code"] == expected_code, res
        assert res["message"] == expected_message, res


class TestDialogDelete:
    @pytest.mark.p1
    def test_delete_single_dialog(self, WebApiAuth, add_dialog_func):
        _, dialog_id = add_dialog_func

        res = list_dialogs(WebApiAuth)
        assert res["code"] == 0, res
        assert len(res["data"]) == 1, res

        payload = {"dialog_ids": [dialog_id]}
        res = delete_dialog(WebApiAuth, payload)
        assert res["code"] == 0, res
        assert res["data"] is True, res

        res = list_dialogs(WebApiAuth)
        assert res["code"] == 0, res
        assert len(res["data"]) == 0, res

    @pytest.mark.p1
    def test_delete_multiple_dialogs(self, WebApiAuth, add_dialogs_func):
        _, dialog_ids = add_dialogs_func

        res = list_dialogs(WebApiAuth)
        assert res["code"] == 0, res
        assert len(res["data"]) == 5, res

        payload = {"dialog_ids": dialog_ids}
        res = delete_dialog(WebApiAuth, payload)
        assert res["code"] == 0, res
        assert res["data"] is True, res

        res = list_dialogs(WebApiAuth)
        assert res["code"] == 0, res
        assert len(res["data"]) == 0, res

    @pytest.mark.p1
    def test_delete_partial_dialogs(self, WebApiAuth, add_dialogs_func):
        _, dialog_ids = add_dialogs_func

        dialogs_to_delete = dialog_ids[:3]
        payload = {"dialog_ids": dialogs_to_delete}
        res = delete_dialog(WebApiAuth, payload)
        assert res["code"] == 0, res
        assert res["data"] is True, res

        res = list_dialogs(WebApiAuth)
        assert res["code"] == 0, res
        assert len(res["data"]) == 2, res

        remaining_ids = [dialog["id"] for dialog in res["data"]]
        for dialog_id in dialog_ids[3:]:
            assert dialog_id in remaining_ids, res

    @pytest.mark.p2
    def test_delete_nonexistent_dialog(self, WebApiAuth):
        fake_dialog_id = "nonexistent_dialog_id"
        payload = {"dialog_ids": [fake_dialog_id]}
        res = delete_dialog(WebApiAuth, payload)
        assert res["code"] == 103, res
        assert "Only owner of dialog authorized for this operation." in res["message"], res

    @pytest.mark.p2
    def test_delete_empty_dialog_ids(self, WebApiAuth):
        payload = {"dialog_ids": []}
        res = delete_dialog(WebApiAuth, payload)
        assert res["code"] == 0, res

    @pytest.mark.p2
    def test_delete_missing_dialog_ids(self, WebApiAuth):
        payload = {}
        res = delete_dialog(WebApiAuth, payload)
        assert res["code"] == 101, res
        assert res["message"] == "required argument are missing: dialog_ids; ", res

    @pytest.mark.p2
    def test_delete_invalid_dialog_ids_format(self, WebApiAuth):
        payload = {"dialog_ids": "not_a_list"}
        res = delete_dialog(WebApiAuth, payload)
        assert res["code"] == 103, res
        assert res["message"] == "Only owner of dialog authorized for this operation.", res

    @pytest.mark.p2
    def test_delete_mixed_valid_invalid_dialogs(self, WebApiAuth, add_dialog_func):
        _, valid_dialog_id = add_dialog_func
        invalid_dialog_id = "nonexistent_dialog_id"

        payload = {"dialog_ids": [valid_dialog_id, invalid_dialog_id]}
        res = delete_dialog(WebApiAuth, payload)
        assert res["code"] == 103, res
        assert res["message"] == "Only owner of dialog authorized for this operation.", res

        res = list_dialogs(WebApiAuth)
        assert res["code"] == 0, res
        assert len(res["data"]) == 1, res

    @pytest.mark.p3
    def test_delete_dialog_concurrent(self, WebApiAuth, add_dialogs_func):
        _, dialog_ids = add_dialogs_func

        count = len(dialog_ids)
        with ThreadPoolExecutor(max_workers=3) as executor:
            futures = [executor.submit(delete_dialog, WebApiAuth, {"dialog_ids": [dialog_id]}) for dialog_id in dialog_ids]

        responses = [future.result() for future in as_completed(futures)]

        successful_deletions = sum(1 for response in responses if response["code"] == 0)
        assert successful_deletions > 0, "No dialogs were successfully deleted"

        res = list_dialogs(WebApiAuth)
        assert res["code"] == 0, res
        assert len(res["data"]) == count - successful_deletions, res

    @pytest.mark.p3
    def test_delete_dialog_idempotent(self, WebApiAuth, add_dialog_func):
        _, dialog_id = add_dialog_func

        payload = {"dialog_ids": [dialog_id]}
        res = delete_dialog(WebApiAuth, payload)
        assert res["code"] == 0, res

        res = delete_dialog(WebApiAuth, payload)
        assert res["code"] == 0, res

    @pytest.mark.p3
    def test_delete_large_batch_dialogs(self, WebApiAuth, add_document):
        dataset_id, _ = add_document

        dialog_ids = batch_create_dialogs(WebApiAuth, 50, [dataset_id])
        assert len(dialog_ids) == 50, "Failed to create 50 dialogs"

        payload = {"dialog_ids": dialog_ids}
        res = delete_dialog(WebApiAuth, payload)
        assert res["code"] == 0, res
        assert res["data"] is True, res

        res = list_dialogs(WebApiAuth)
        assert res["code"] == 0, res
        assert len(res["data"]) == 0, res

    @pytest.mark.p3
    def test_delete_dialog_with_special_characters(self, WebApiAuth):
        payload = {"name": "Dialog with 特殊字符 and émojis 🤖", "description": "Test dialog with special characters", "prompt_config": {"system": "You are a helpful assistant.", "parameters": []}}
        create_res = create_dialog(WebApiAuth, payload)
        assert create_res["code"] == 0, create_res
        dialog_id = create_res["data"]["id"]

        delete_payload = {"dialog_ids": [dialog_id]}
        res = delete_dialog(WebApiAuth, delete_payload)
        assert res["code"] == 0, res
        assert res["data"] is True, res

        res = list_dialogs(WebApiAuth)
        assert res["code"] == 0, res
        assert len(res["data"]) == 0, res

    @pytest.mark.p3
    def test_delete_dialog_preserves_other_user_dialogs(self, WebApiAuth, add_dialog_func):
        _, dialog_id = add_dialog_func

        payload = {"dialog_ids": [dialog_id]}
        res = delete_dialog(WebApiAuth, payload)
        assert res["code"] == 0, res

```

## High-Level Overview

This is a Python Source Code located at `test/testcases/test_web_api/test_dialog_app/test_delete_dialogs.py`.

Contains 2 class(es) and 14 function(s)/method(s).

## Structure Analysis

**Classes** (2): TestAuthorization, TestDialogDelete
**Top-level Functions** (14): test_auth_invalid, test_delete_single_dialog, test_delete_multiple_dialogs, test_delete_partial_dialogs, test_delete_nonexistent_dialog, test_delete_empty_dialog_ids, test_delete_missing_dialog_ids, test_delete_invalid_dialog_ids_format, test_delete_mixed_valid_invalid_dialogs, test_delete_dialog_concurrent, test_delete_dialog_idempotent, test_delete_large_batch_dialogs, test_delete_dialog_with_special_characters, test_delete_dialog_preserves_other_user_dialogs

## Detailed Component Breakdown

### Class: `TestAuthorization`

Methods (1): test_auth_invalid

### Class: `TestDialogDelete`

Methods (13): test_delete_single_dialog, test_delete_multiple_dialogs, test_delete_partial_dialogs, test_delete_nonexistent_dialog, test_delete_empty_dialog_ids, test_delete_missing_dialog_ids, test_delete_invalid_dialog_ids_format, test_delete_mixed_valid_invalid_dialogs, test_delete_dialog_concurrent, test_delete_dialog_idempotent, test_delete_large_batch_dialogs, test_delete_dialog_with_special_characters, test_delete_dialog_preserves_other_user_dialogs


## Dependencies & Imports

- `common`
- `concurrent.futures`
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

This appears to be a test file with approximately 15 test case(s).

## Keywords Extracted

24 keywords identified. See [test_delete_dialogs.py_kw.md](./test_delete_dialogs.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.476967*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
