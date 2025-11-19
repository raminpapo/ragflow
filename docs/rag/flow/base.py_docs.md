# File Documentation: base.py

## File Metadata
- **Path**: `rag/flow/base.py`
- **Type**: Python Source Code
- **Size**: 2,218 bytes (2.17 KB)
- **Lines**: 62
- **Words**: 259
- **Characters**: 2,218
- **Last Modified**: 2025-11-19T02:13:23.835577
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
import logging
import os
import time
from functools import partial
from typing import Any
import trio
from agent.component.base import ComponentBase, ComponentParamBase
from common.connection_utils import timeout


class ProcessParamBase(ComponentParamBase):
    def __init__(self):
        super().__init__()
        self.timeout = 100000000
        self.persist_logs = True


class ProcessBase(ComponentBase):
    def __init__(self, pipeline, id, param: ProcessParamBase):
        super().__init__(pipeline, id, param)
        if hasattr(self._canvas, "callback"):
            self.callback = partial(self._canvas.callback, id)
        else:
            self.callback = partial(lambda *args, **kwargs: None, id)

    async def invoke(self, **kwargs) -> dict[str, Any]:
        self.set_output("_created_time", time.perf_counter())
        for k, v in kwargs.items():
            self.set_output(k, v)
        try:
            with trio.fail_after(self._param.timeout):
                await self._invoke(**kwargs)
                self.callback(1, "Done")
        except Exception as e:
            if self.get_exception_default_value():
                self.set_exception_default_value()
            else:
                self.set_output("_ERROR", str(e))
            logging.exception(e)
            self.callback(-1, str(e))
        self.set_output("_elapsed_time", time.perf_counter() - self.output("_created_time"))
        return self.output()

    @timeout(int(os.environ.get("COMPONENT_EXEC_TIMEOUT", 10 * 60)))
    async def _invoke(self, **kwargs):
        raise NotImplementedError()

```

## High-Level Overview

This is a Python Source Code located at `rag/flow/base.py`.

Contains 2 class(es) and 2 function(s)/method(s).

## Structure Analysis

**Classes** (2): ProcessParamBase, ProcessBase
**Top-level Functions** (2): __init__, __init__

## Detailed Component Breakdown

### Class: `ProcessParamBase`

Methods (1): __init__

### Class: `ProcessBase`

Methods (3): __init__, invoke, _invoke


## Dependencies & Imports

- `agent.component.base`
- `common.connection_utils`
- `functools`
- `logging`
- `os`
- `time`
- `trio`
- `typing`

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

- Potential test files: `rag/flow/base_test.py`, `rag/flow/base.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

17 keywords identified. See [base.py_kw.md](./base.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.645451*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
