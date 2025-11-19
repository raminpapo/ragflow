# File Documentation: configs.py

## File Metadata
- **Path**: `api/utils/configs.py`
- **Type**: Python Source Code
- **Size**: 1,873 bytes (1.83 KB)
- **Lines**: 62
- **Words**: 215
- **Characters**: 1,873
- **Last Modified**: 2025-11-19T02:13:23.737576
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

import io
import base64
import pickle
from api.utils.common import bytes_to_string, string_to_bytes
from common.config_utils import get_base_config

safe_module = {
    'numpy',
    'rag_flow'
}


class RestrictedUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        import importlib
        if module.split('.')[0] in safe_module:
            _module = importlib.import_module(module)
            return getattr(_module, name)
        # Forbid everything else.
        raise pickle.UnpicklingError("global '%s.%s' is forbidden" %
                                     (module, name))


def restricted_loads(src):
    """Helper function analogous to pickle.loads()."""
    return RestrictedUnpickler(io.BytesIO(src)).load()


def serialize_b64(src, to_str=False):
    dest = base64.b64encode(pickle.dumps(src))
    if not to_str:
        return dest
    else:
        return bytes_to_string(dest)


def deserialize_b64(src):
    src = base64.b64decode(
        string_to_bytes(src) if isinstance(
            src, str) else src)
    use_deserialize_safe_module = get_base_config(
        'use_deserialize_safe_module', False)
    if use_deserialize_safe_module:
        return restricted_loads(src)
    return pickle.loads(src)

```

## High-Level Overview

This is a Python Source Code located at `api/utils/configs.py`.

Contains 1 class(es) and 4 function(s)/method(s).

## Structure Analysis

**Classes** (1): RestrictedUnpickler
**Top-level Functions** (4): find_class, restricted_loads, serialize_b64, deserialize_b64

## Detailed Component Breakdown

### Class: `RestrictedUnpickler`

Methods (1): find_class


## Dependencies & Imports

- `api.utils.common`
- `base64`
- `common.config_utils`
- `importlib`
- `io`
- `pickle`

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

- Potential test files: `api/utils/configs_test.py`, `api/utils/configs.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

13 keywords identified. See [configs.py_kw.md](./configs.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.673705*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
