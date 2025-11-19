# File Documentation: __init__.py

## File Metadata
- **Path**: `sdk/python/test/libs/utils/__init__.py`
- **Type**: Python Source Code
- **Size**: 2,034 bytes (1.99 KB)
- **Lines**: 64
- **Words**: 252
- **Characters**: 2,034
- **Last Modified**: 2025-11-19T02:13:23.959579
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

import base64
import functools
import hashlib
import time
from pathlib import Path


def encode_avatar(image_path):
    with Path.open(image_path, "rb") as file:
        binary_data = file.read()
    base64_encoded = base64.b64encode(binary_data).decode("utf-8")
    return base64_encoded


def compare_by_hash(file1, file2, algorithm="sha256"):
    def _calc_hash(file_path):
        hash_func = hashlib.new(algorithm)
        with open(file_path, "rb") as f:
            while chunk := f.read(8192):
                hash_func.update(chunk)
        return hash_func.hexdigest()

    return _calc_hash(file1) == _calc_hash(file2)


def wait_for(timeout=10, interval=1, error_msg="Timeout"):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            start_time = time.time()
            while True:
                result = func(*args, **kwargs)
                if result is True:
                    return result
                elapsed = time.time() - start_time
                if elapsed > timeout:
                    assert False, error_msg
                time.sleep(interval)

        return wrapper

    return decorator


def is_sorted(data, field, descending=True):
    timestamps = [ds[field] for ds in data]
    return all(a >= b for a, b in zip(timestamps, timestamps[1:])) if descending else all(a <= b for a, b in zip(timestamps, timestamps[1:]))

```

## High-Level Overview

This is a Python Source Code located at `sdk/python/test/libs/utils/__init__.py`.

## Structure Analysis

**Top-level Functions** (7): encode_avatar, compare_by_hash, _calc_hash, wait_for, decorator, wrapper, is_sorted

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `base64`
- `functools`
- `hashlib`
- `pathlib`
- `time`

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

- Potential test files: `sdk/python/test/libs/utils/__init___test.py`, `sdk/python/test/libs/utils/__init__.test.py`

## Testing

This appears to be a test file with approximately 0 test case(s).

## Keywords Extracted

13 keywords identified. See [__init__.py_kw.md](./__init__.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.022702*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
