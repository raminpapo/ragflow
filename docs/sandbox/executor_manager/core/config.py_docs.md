# File Documentation: config.py

## File Metadata
- **Path**: `sandbox/executor_manager/core/config.py`
- **Type**: Python Source Code
- **Size**: 1,434 bytes (1.40 KB)
- **Lines**: 44
- **Words**: 171
- **Characters**: 1,431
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
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from util import format_timeout_duration, parse_timeout_duration

from core.container import init_containers, teardown_containers
from core.logger import logger

TIMEOUT = parse_timeout_duration(os.getenv("SANDBOX_TIMEOUT", "10s"))


@asynccontextmanager
async def _lifespan(app: FastAPI):
    """Asynchronous lifecycle management"""
    size = int(os.getenv("SANDBOX_EXECUTOR_MANAGER_POOL_SIZE", 1))

    success_count, total_task_count = await init_containers(size)
    logger.info(f"\n📊 Container pool initialization complete: {success_count}/{total_task_count} available")

    yield

    await teardown_containers()


def init():
    logger.info(f"Global timeout: {format_timeout_duration(TIMEOUT)}")
    return _lifespan

```

## High-Level Overview

This is a Python Source Code located at `sandbox/executor_manager/core/config.py`.

## Structure Analysis

**Top-level Functions** (1): init

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `contextlib`
- `core.container`
- `core.logger`
- `fastapi`
- `os`
- `util`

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

- Potential test files: `sandbox/executor_manager/core/config_test.py`, `sandbox/executor_manager/core/config.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [config.py_kw.md](./config.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:09.919937*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
