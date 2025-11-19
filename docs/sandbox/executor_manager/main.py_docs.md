# File Documentation: main.py

## File Metadata
- **Path**: `sandbox/executor_manager/main.py`
- **Type**: Python Source Code
- **Size**: 999 bytes (0.98 KB)
- **Lines**: 26
- **Words**: 136
- **Characters**: 999
- **Last Modified**: 2025-11-19T02:13:23.945579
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
from api.routes import router as api_router
from core.config import init
from fastapi import FastAPI
from services.limiter import limiter, rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

app = FastAPI(lifespan=init())
app.include_router(api_router)
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, rate_limit_exceeded_handler)

```

## High-Level Overview

This is a Python Source Code located at `sandbox/executor_manager/main.py`.

## Structure Analysis

Structure analysis not available for this file type.

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `api.routes`
- `core.config`
- `fastapi`
- `services.limiter`
- `slowapi.errors`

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

- Potential test files: `sandbox/executor_manager/main_test.py`, `sandbox/executor_manager/main.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [main.py_kw.md](./main.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:09.927254*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
