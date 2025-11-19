# Documentation: common.py

**Path**: `api/utils/common.py`  
**Lines**: 25  
**Size**: 816 bytes  
**Type**: .py  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:24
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

def string_to_bytes(string):
    return string if isinstance(
        string, bytes) else string.encode(encoding="utf-8")


def bytes_to_string(byte):
    return byte.decode(encoding="utf-8")


```

## Overview

**Functions Defined** (2): string_to_bytes, bytes_to_string


## Detailed Component Walkthrough

### Function: `string_to_bytes`

**Signature**: `string_to_bytes(string)`

### Function: `bytes_to_string`

**Signature**: `bytes_to_string(byte)`


## Dependencies and Relationships


**Related Files in `api/utils/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_common.py`, `common_test.py`

**Running tests**:
```bash
pytest api/utils/common.py
```