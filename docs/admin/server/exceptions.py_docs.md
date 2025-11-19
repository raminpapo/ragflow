# Documentation: exceptions.py

**Path**: `admin/server/exceptions.py`  
**Lines**: 17  
**Size**: 583 bytes  
**Type**: .py  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:24
- **Permissions**: 644

## Original Source Code

```py
class AdminException(Exception):
    def __init__(self, message, code=400):
        super().__init__(message)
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
```

## Overview

**Classes Defined** (4): AdminException, UserNotFoundError, UserAlreadyExistsError, CannotDeleteAdminError

**Functions Defined** (4): __init__, __init__, __init__, __init__


## Detailed Component Walkthrough

### Class: `AdminException`

**Methods**: __init__

### Class: `UserNotFoundError`

**Methods**: __init__

### Class: `UserAlreadyExistsError`

**Methods**: __init__

### Class: `CannotDeleteAdminError`

**Methods**: __init__

### Function: `__init__`

**Signature**: `__init__(self, message, code=400)`

### Function: `__init__`

**Signature**: `__init__(self, username)`

### Function: `__init__`

**Signature**: `__init__(self, username)`

### Function: `__init__`

**Signature**: `__init__(self)`


## Dependencies and Relationships


**Related Files in `admin/server/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_exceptions.py`, `exceptions_test.py`

**Running tests**:
```bash
pytest admin/server/exceptions.py
```