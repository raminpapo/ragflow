# File Documentation: iterationitem.py

## File Metadata
- **Path**: `agent/component/iterationitem.py`
- **Type**: Python Source Code
- **Size**: 2,860 bytes (2.79 KB)
- **Lines**: 92
- **Words**: 320
- **Characters**: 2,860
- **Last Modified**: 2025-11-19T02:13:23.693576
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
from abc import ABC
from agent.component.base import ComponentBase, ComponentParamBase


class IterationItemParam(ComponentParamBase):
    """
    Define the IterationItem component parameters.
    """
    def check(self):
        return True


class IterationItem(ComponentBase, ABC):
    component_name = "IterationItem"

    def __init__(self, canvas, id, param: ComponentParamBase):
        super().__init__(canvas, id, param)
        self._idx = 0

    def _invoke(self, **kwargs):
        if self.check_if_canceled("IterationItem processing"):
            return

        parent = self.get_parent()
        arr = self._canvas.get_variable_value(parent._param.items_ref)
        if not isinstance(arr, list):
            self._idx = -1
            raise Exception(parent._param.items_ref + " must be an array, but its type is "+str(type(arr)))

        if self._idx > 0:
            if self.check_if_canceled("IterationItem processing"):
                return
            self.output_collation()

        if self._idx >= len(arr):
            self._idx = -1
            return

        if self.check_if_canceled("IterationItem processing"):
            return

        self.set_output("item", arr[self._idx])
        self.set_output("index", self._idx)

        self._idx += 1

    def output_collation(self):
        pid = self.get_parent()._id
        for cid in self._canvas.components.keys():
            obj = self._canvas.get_component_obj(cid)
            p = obj.get_parent()
            if not p:
                continue
            if p._id != pid:
                continue

            if p.component_name.lower() in ["categorize", "message", "switch", "userfillup", "interationitem"]:
                continue

            for k, o in p._param.outputs.items():
                if "ref" not in o:
                    continue
                _cid, var = o["ref"].split("@")
                if _cid != cid:
                    continue
                res = p.output(k)
                if not res:
                    res = []
                res.append(obj.output(var))
                p.set_output(k, res)

    def end(self):
        return self._idx == -1

    def thoughts(self) -> str:
        return "Next turn..."

```

## High-Level Overview

This is a Python Source Code located at `agent/component/iterationitem.py`.

Contains 2 class(es) and 6 function(s)/method(s).

## Structure Analysis

**Classes** (2): IterationItemParam, IterationItem
**Top-level Functions** (6): check, __init__, _invoke, output_collation, end, thoughts

## Detailed Component Breakdown

### Class: `IterationItemParam`

Methods (1): check

### Class: `IterationItem`

Methods (5): __init__, _invoke, output_collation, end, thoughts


## Dependencies & Imports

- `abc`
- `agent.component.base`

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

- Potential test files: `agent/component/iterationitem_test.py`, `agent/component/iterationitem.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

13 keywords identified. See [iterationitem.py_kw.md](./iterationitem.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.162704*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
