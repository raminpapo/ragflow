# Documentation: degrees.py

**Path**: `deepdoc/parser/resume/entities/degrees.py`  
**Lines**: 45  
**Size**: 1044 bytes  
**Type**: .py  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```py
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

## Overview

**Functions Defined** (2): get_name, get_id

**Global Constants** (2): TBL, TBL_


## Detailed Component Walkthrough

### Function: `get_name`

**Signature**: `get_name(id)`

### Function: `get_id`

**Signature**: `get_id(nm)`


## Dependencies and Relationships


**Related Files in `deepdoc/parser/resume/entities/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_degrees.py`, `degrees_test.py`

**Running tests**:
```bash
pytest deepdoc/parser/resume/entities/degrees.py
```