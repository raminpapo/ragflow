# File Documentation: degrees.py

## File Metadata
- **Path**: `deepdoc/parser/resume/entities/degrees.py`
- **Type**: Python Source Code
- **Size**: 1,092 bytes (1.07 KB)
- **Lines**: 45
- **Words**: 153
- **Characters**: 1,044
- **Last Modified**: 2025-11-19T02:13:23.763577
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

TBL = {
    "94": "EMBA",
    "6": "MBA",
    "95": "MPA",
    "92": "专升本",
    "4": "专科",
    "90": "中专",
    "91": "中技",
    "86": "初中",
    "3": "博士",
    "10": "博士后",
    "1": "本科",
    "2": "硕士",
    "87": "职高",
    "89": "高中",
}

TBL_ = {v: k for k, v in TBL.items()}


def get_name(id):
    return TBL.get(str(id), "")


def get_id(nm):
    if not nm:
        return ""
    return TBL_.get(nm.upper().strip(), "")

```

## High-Level Overview

This is a Python Source Code located at `deepdoc/parser/resume/entities/degrees.py`.

## Structure Analysis

**Top-level Functions** (2): get_name, get_id

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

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

- Potential test files: `deepdoc/parser/resume/entities/degrees_test.py`, `deepdoc/parser/resume/entities/degrees.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [degrees.py_kw.md](./degrees.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.949194*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
