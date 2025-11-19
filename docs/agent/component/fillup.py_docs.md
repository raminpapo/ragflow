# File Documentation: fillup.py

## File Metadata
- **Path**: `agent/component/fillup.py`
- **Type**: Python Source Code
- **Size**: 2,240 bytes (2.19 KB)
- **Lines**: 70
- **Words**: 253
- **Characters**: 2,240
- **Last Modified**: 2025-11-19T02:13:23.692576
- **Extension**: `.py`

## Original Source

```python
#
#  Copyright 2024 The InfiniFlow Authors. All Rights Reserved.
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
import json
import re
from functools import partial

from agent.component.base import ComponentParamBase, ComponentBase


class UserFillUpParam(ComponentParamBase):

    def __init__(self):
        super().__init__()
        self.enable_tips = True
        self.tips = "Please fill up the form"

    def check(self) -> bool:
        return True


class UserFillUp(ComponentBase):
    component_name = "UserFillUp"

    def _invoke(self, **kwargs):
        if self.check_if_canceled("UserFillUp processing"):
            return

        if self._param.enable_tips:
            content = self._param.tips
            for k, v in self.get_input_elements_from_text(self._param.tips).items():
                v = v["value"]
                ans = ""
                if isinstance(v, partial):
                    for t in v():
                        ans += t
                elif isinstance(v, list):
                    ans = ",".join([str(vv) for vv in v])
                elif not isinstance(v, str):
                    try:
                        ans = json.dumps(v, ensure_ascii=False)
                    except Exception:
                        pass
                else:
                    ans = v
                if not ans:
                    ans = ""
                content = re.sub(r"\{%s\}"%k, ans, content)

            self.set_output("tips", content)
        for k, v in kwargs.get("inputs", {}).items():
            if self.check_if_canceled("UserFillUp processing"):
                return
            self.set_output(k, v)

    def thoughts(self) -> str:
        return "Waiting for your input..."

```

## High-Level Overview

This is a Python Source Code located at `agent/component/fillup.py`.

Contains 2 class(es) and 4 function(s)/method(s).

## Structure Analysis

**Classes** (2): UserFillUpParam, UserFillUp
**Top-level Functions** (4): __init__, check, _invoke, thoughts

## Detailed Component Breakdown

### Class: `UserFillUpParam`

Methods (2): __init__, check

### Class: `UserFillUp`

Methods (2): _invoke, thoughts


## Dependencies & Imports

- `agent.component.base`
- `functools`
- `json`
- `re`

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

- Potential test files: `agent/component/fillup_test.py`, `agent/component/fillup.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

13 keywords identified. See [fillup.py_kw.md](./fillup.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.156514*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
