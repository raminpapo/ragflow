# Documentation: exceptions.py

**Path**: `api/common/exceptions.py`  
**Lines**: 44  
**Size**: 1377 bytes  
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

## Overview

**Classes Defined** (5): AdminException, UserNotFoundError, UserAlreadyExistsError, CannotDeleteAdminError, NotAdminError

**Functions Defined** (5): __init__, __init__, __init__, __init__, __init__


## Detailed Component Walkthrough

### Class: `AdminException`

**Methods**: __init__

### Class: `UserNotFoundError`

**Methods**: __init__

### Class: `UserAlreadyExistsError`

**Methods**: __init__

### Class: `CannotDeleteAdminError`

**Methods**: __init__

### Class: `NotAdminError`

**Methods**: __init__

### Function: `__init__`

**Signature**: `__init__(self, message, code=400)`

### Function: `__init__`

**Signature**: `__init__(self, username)`

### Function: `__init__`

**Signature**: `__init__(self, username)`

### Function: `__init__`

**Signature**: `__init__(self)`

### Function: `__init__`

**Signature**: `__init__(self, username)`


## Dependencies and Relationships


**Related Files in `api/common/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_exceptions.py`, `exceptions_test.py`

**Running tests**:
```bash
pytest api/common/exceptions.py
```