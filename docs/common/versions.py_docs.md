# File Documentation: versions.py

## File Metadata
- **Path**: `common/versions.py`
- **Type**: Python Source Code
- **Size**: 1,569 bytes (1.53 KB)
- **Lines**: 51
- **Words**: 176
- **Characters**: 1,569
- **Last Modified**: 2025-11-19T02:13:23.755576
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
import subprocess

RAGFLOW_VERSION_INFO = "unknown"


def get_ragflow_version() -> str:
    global RAGFLOW_VERSION_INFO
    if RAGFLOW_VERSION_INFO != "unknown":
        return RAGFLOW_VERSION_INFO
    version_path = os.path.abspath(
        os.path.join(
            os.path.dirname(os.path.realpath(__file__)), os.pardir, "VERSION"
        )
    )
    if os.path.exists(version_path):
        with open(version_path, "r") as f:
            RAGFLOW_VERSION_INFO = f.read().strip()
    else:
        RAGFLOW_VERSION_INFO = get_closest_tag_and_count()
    return RAGFLOW_VERSION_INFO


def get_closest_tag_and_count():
    try:
        # Get the current commit hash
        version_info = (
            subprocess.check_output(["git", "describe", "--tags", "--match=v*", "--first-parent", "--always"])
            .strip()
            .decode("utf-8")
        )
        return version_info
    except Exception:
        return "unknown"

```

## High-Level Overview

This is a Python Source Code located at `common/versions.py`.

## Structure Analysis

**Top-level Functions** (2): get_ragflow_version, get_closest_tag_and_count

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `os`
- `subprocess`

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

- Potential test files: `common/versions_test.py`, `common/versions.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [versions.py_kw.md](./versions.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.868385*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
