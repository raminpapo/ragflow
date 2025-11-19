# Documentation: settings.py

**Path**: `agent/settings.py`  
**Lines**: 19  
**Size**: 660 bytes  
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

FLOAT_ZERO = 1e-8
PARAM_MAXDEPTH = 5

```

## Overview

**Global Constants** (2): FLOAT_ZERO, PARAM_MAXDEPTH


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `agent/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_settings.py`, `settings_test.py`

**Running tests**:
```bash
pytest agent/settings.py
```