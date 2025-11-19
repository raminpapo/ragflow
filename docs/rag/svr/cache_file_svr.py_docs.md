# File Documentation: cache_file_svr.py

## File Metadata
- **Path**: `rag/svr/cache_file_svr.py`
- **Type**: Python Source Code
- **Size**: 1,855 bytes (1.81 KB)
- **Lines**: 60
- **Words**: 216
- **Characters**: 1,855
- **Last Modified**: 2025-11-19T02:13:23.913578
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
import logging
import time
import traceback

from api.db.db_models import close_connection
from api.db.services.task_service import TaskService
from rag.utils.redis_conn import REDIS_CONN
from common import settings


def collect():
    doc_locations = TaskService.get_ongoing_doc_name()
    logging.debug(doc_locations)
    if len(doc_locations) == 0:
        time.sleep(1)
        return None
    return doc_locations


def main():
    locations = collect()
    if not locations:
        return
    logging.info(f"TASKS: {len(locations)}")
    for kb_id, loc in locations:
        try:
            if REDIS_CONN.is_alive():
                try:
                    key = "{}/{}".format(kb_id, loc)
                    if REDIS_CONN.exist(key):
                        continue
                    file_bin = settings.STORAGE_IMPL.get(kb_id, loc)
                    REDIS_CONN.transaction(key, file_bin, 12 * 60)
                    logging.info("CACHE: {}".format(loc))
                except Exception as e:
                    traceback.print_stack(e)
        except Exception as e:
            traceback.print_stack(e)


if __name__ == "__main__":
    while True:
        main()
        close_connection()
        time.sleep(1)
```

## High-Level Overview

This is a Python Source Code located at `rag/svr/cache_file_svr.py`.

## Structure Analysis

**Top-level Functions** (2): collect, main

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `api.db.db_models`
- `api.db.services.task_service`
- `common`
- `logging`
- `rag.utils.redis_conn`
- `time`
- `traceback`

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

- Potential test files: `rag/svr/cache_file_svr_test.py`, `rag/svr/cache_file_svr.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [cache_file_svr.py_kw.md](./cache_file_svr.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:09.826404*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
