# File Documentation: signal_utils.py

## File Metadata
- **Path**: `common/signal_utils.py`
- **Type**: Python Source Code
- **Size**: 2,066 bytes (2.02 KB)
- **Lines**: 56
- **Words**: 253
- **Characters**: 2,066
- **Last Modified**: 2025-11-19T02:13:23.754576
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
import sys
from datetime import datetime
import logging
import tracemalloc
from common.log_utils import get_project_base_directory

# SIGUSR1 handler: start tracemalloc and take snapshot
def start_tracemalloc_and_snapshot(signum, frame):
    if not tracemalloc.is_tracing():
        logging.info("start tracemalloc")
        tracemalloc.start()
    else:
        logging.info("tracemalloc is already running")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    snapshot_file = f"snapshot_{timestamp}.trace"
    snapshot_file = os.path.abspath(os.path.join(get_project_base_directory(), "logs", f"{os.getpid()}_snapshot_{timestamp}.trace"))

    snapshot = tracemalloc.take_snapshot()
    snapshot.dump(snapshot_file)
    current, peak = tracemalloc.get_traced_memory()
    if sys.platform == "win32":
        import  psutil
        process = psutil.Process()
        max_rss = process.memory_info().rss / 1024
    else:
        import resource
        max_rss = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    logging.info(f"taken snapshot {snapshot_file}. max RSS={max_rss / 1000:.2f} MB, current memory usage: {current / 10**6:.2f} MB, Peak memory usage: {peak / 10**6:.2f} MB")


# SIGUSR2 handler: stop tracemalloc
def stop_tracemalloc(signum, frame):
    if tracemalloc.is_tracing():
        logging.info("stop tracemalloc")
        tracemalloc.stop()
    else:
        logging.info("tracemalloc not running")

```

## High-Level Overview

This is a Python Source Code located at `common/signal_utils.py`.

## Structure Analysis

**Top-level Functions** (2): start_tracemalloc_and_snapshot, stop_tracemalloc

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `common.log_utils`
- `datetime`
- `logging`
- `os`
- `psutil`
- `resource`
- `sys`
- `tracemalloc`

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

- Potential test files: `common/signal_utils_test.py`, `common/signal_utils.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [signal_utils.py_kw.md](./signal_utils.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.861034*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
