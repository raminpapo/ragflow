# File Documentation: limiter.py

## File Metadata
- **Path**: `sandbox/executor_manager/services/limiter.py`
- **Type**: Python Source Code
- **Size**: 1,452 bytes (1.42 KB)
- **Lines**: 39
- **Words**: 172
- **Characters**: 1,452
- **Last Modified**: 2025-11-19T02:13:23.947579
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
from fastapi import Request
from fastapi.responses import JSONResponse
from models.enums import ResultStatus
from models.schemas import CodeExecutionResult
from slowapi import Limiter
from slowapi.errors import RateLimitExceeded
from slowapi.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)


async def rate_limit_exceeded_handler(request: Request, exc: Exception) -> JSONResponse:
    if isinstance(exc, RateLimitExceeded):
        return JSONResponse(
            content=CodeExecutionResult(
                status=ResultStatus.PROGRAM_RUNNER_ERROR,
                stdout="",
                stderr="Too many requests, please try again later",
                exit_code=-429,
                detail="Too many requests, please try again later",
            ).model_dump(),
        )
    raise exc

```

## High-Level Overview

This is a Python Source Code located at `sandbox/executor_manager/services/limiter.py`.

## Structure Analysis

Structure analysis not available for this file type.

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `fastapi.responses`
- `fastapi`
- `models.enums`
- `models.schemas`
- `slowapi.errors`
- `slowapi.util`
- `slowapi`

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

- Potential test files: `sandbox/executor_manager/services/limiter_test.py`, `sandbox/executor_manager/services/limiter.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [limiter.py_kw.md](./limiter.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:09.943389*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
