# File Documentation: routes.py

## File Metadata
- **Path**: `sandbox/executor_manager/api/routes.py`
- **Type**: Python Source Code
- **Size**: 814 bytes (0.79 KB)
- **Lines**: 25
- **Words**: 114
- **Characters**: 814
- **Last Modified**: 2025-11-19T02:13:23.920578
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
from fastapi import APIRouter

from api.handlers import healthz_handler, run_code_handler

router = APIRouter()

router.get("/healthz")(healthz_handler)
router.post("/run")(run_code_handler)


```

## High-Level Overview

This is a Python Source Code located at `sandbox/executor_manager/api/routes.py`.

## Structure Analysis

Structure analysis not available for this file type.

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `api.handlers`
- `fastapi`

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

- Potential test files: `sandbox/executor_manager/api/routes_test.py`, `sandbox/executor_manager/api/routes.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [routes.py_kw.md](./routes.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:09.916416*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
