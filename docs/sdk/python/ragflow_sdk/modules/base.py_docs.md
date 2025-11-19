# File Documentation: base.py

## File Metadata
- **Path**: `sdk/python/ragflow_sdk/modules/base.py`
- **Type**: Python Source Code
- **Size**: 1,824 bytes (1.78 KB)
- **Lines**: 59
- **Words**: 242
- **Characters**: 1,824
- **Last Modified**: 2025-11-19T02:13:23.955579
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


class Base:
    def __init__(self, rag, res_dict):
        self.rag = rag
        self._update_from_dict(rag, res_dict)

    def _update_from_dict(self, rag, res_dict):
        for k, v in res_dict.items():
            if isinstance(v, dict):
                self.__dict__[k] = Base(rag, v)
            else:
                self.__dict__[k] = v

    def to_json(self):
        pr = {}
        for name in dir(self):
            value = getattr(self, name)
            if not name.startswith("__") and not callable(value) and name != "rag":
                if isinstance(value, Base):
                    pr[name] = value.to_json()
                else:
                    pr[name] = value
        return pr

    def post(self, path, json=None, stream=False, files=None):
        res = self.rag.post(path, json, stream=stream, files=files)
        return res

    def get(self, path, params=None):
        res = self.rag.get(path, params)
        return res

    def rm(self, path, json):
        res = self.rag.delete(path, json)
        return res

    def put(self, path, json):
        res = self.rag.put(path, json)
        return res

    def __str__(self):
        return str(self.to_json())

```

## High-Level Overview

This is a Python Source Code located at `sdk/python/ragflow_sdk/modules/base.py`.

Contains 1 class(es) and 8 function(s)/method(s).

## Structure Analysis

**Classes** (1): Base
**Top-level Functions** (8): __init__, _update_from_dict, to_json, post, get, rm, put, __str__

## Detailed Component Breakdown

### Class: `Base`

Methods (8): __init__, _update_from_dict, to_json, post, get, rm, put, __str__


## Dependencies & Imports

No dependencies detected.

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

- Potential test files: `sdk/python/ragflow_sdk/modules/base_test.py`, `sdk/python/ragflow_sdk/modules/base.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [base.py_kw.md](./base.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:09.996936*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
