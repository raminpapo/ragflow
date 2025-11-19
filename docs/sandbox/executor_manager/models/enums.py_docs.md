# File Documentation: enums.py

## File Metadata
- **Path**: `sandbox/executor_manager/models/enums.py`
- **Type**: Python Source Code
- **Size**: 1,365 bytes (1.33 KB)
- **Lines**: 48
- **Words**: 150
- **Characters**: 1,365
- **Last Modified**: 2025-11-19T02:13:23.946579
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
from enum import Enum


class SupportLanguage(str, Enum):
    PYTHON = "python"
    NODEJS = "nodejs"


class ResultStatus(str, Enum):
    SUCCESS = "success"
    PROGRAM_ERROR = "program_error"
    RESOURCE_LIMIT_EXCEEDED = "resource_limit_exceeded"
    UNAUTHORIZED_ACCESS = "unauthorized_access"
    RUNTIME_ERROR = "runtime_error"
    PROGRAM_RUNNER_ERROR = "program_runner_error"


class ResourceLimitType(str, Enum):
    TIME = "time"
    MEMORY = "memory"
    OUTPUT = "output"


class UnauthorizedAccessType(str, Enum):
    DISALLOWED_SYSCALL = "disallowed_syscall"
    FILE_ACCESS = "file_access"
    NETWORK_ACCESS = "network_access"


class RuntimeErrorType(str, Enum):
    SIGNALLED = "signalled"
    NONZERO_EXIT = "nonzero_exit"

```

## High-Level Overview

This is a Python Source Code located at `sandbox/executor_manager/models/enums.py`.

Contains 5 class(es) and 0 function(s)/method(s).

## Structure Analysis

**Classes** (5): SupportLanguage, ResultStatus, ResourceLimitType, UnauthorizedAccessType, RuntimeErrorType

## Detailed Component Breakdown

### Class: `SupportLanguage`

### Class: `ResultStatus`

### Class: `ResourceLimitType`

### Class: `UnauthorizedAccessType`

### Class: `RuntimeErrorType`


## Dependencies & Imports

- `enum`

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

- Potential test files: `sandbox/executor_manager/models/enums_test.py`, `sandbox/executor_manager/models/enums.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [enums.py_kw.md](./enums.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:09.930909*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
