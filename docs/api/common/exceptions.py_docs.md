# File Documentation: exceptions.py

## File Metadata
- **Path**: `api/common/exceptions.py`
- **Type**: Python Source Code
- **Size**: 1,377 bytes (1.34 KB)
- **Lines**: 44
- **Words**: 174
- **Characters**: 1,377
- **Last Modified**: 2025-11-19T02:13:23.725576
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


class AdminException(Exception):
    def __init__(self, message, code=400):
        super().__init__(message)
        self.type = "admin"
        self.code = code
        self.message = message


class UserNotFoundError(AdminException):
    def __init__(self, username):
        super().__init__(f"User '{username}' not found", 404)


class UserAlreadyExistsError(AdminException):
    def __init__(self, username):
        super().__init__(f"User '{username}' already exists", 409)


class CannotDeleteAdminError(AdminException):
    def __init__(self):
        super().__init__("Cannot delete admin account", 403)


class NotAdminError(AdminException):
    def __init__(self, username):
        super().__init__(f"User '{username}' is not admin", 403)

```

## High-Level Overview

This is a Python Source Code located at `api/common/exceptions.py`.

Contains 5 class(es) and 5 function(s)/method(s).

## Structure Analysis

**Classes** (5): AdminException, UserNotFoundError, UserAlreadyExistsError, CannotDeleteAdminError, NotAdminError
**Top-level Functions** (5): __init__, __init__, __init__, __init__, __init__

## Detailed Component Breakdown

### Class: `AdminException`

Methods (1): __init__

### Class: `UserNotFoundError`

Methods (1): __init__

### Class: `UserAlreadyExistsError`

Methods (1): __init__

### Class: `CannotDeleteAdminError`

Methods (1): __init__

### Class: `NotAdminError`

Methods (1): __init__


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

- Potential test files: `api/common/exceptions_test.py`, `api/common/exceptions.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [exceptions.py_kw.md](./exceptions.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.538265*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
