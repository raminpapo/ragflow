# File Documentation: exceptions.py

## File Metadata
- **Path**: `admin/server/exceptions.py`
- **Type**: Python Source Code
- **Size**: 583 bytes (0.57 KB)
- **Lines**: 17
- **Words**: 61
- **Characters**: 583
- **Last Modified**: 2025-11-19T02:13:23.661575
- **Extension**: `.py`

## Original Source

```python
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

## High-Level Overview

This is a Python Source Code located at `admin/server/exceptions.py`.

Contains 4 class(es) and 4 function(s)/method(s).

## Structure Analysis

**Classes** (4): AdminException, UserNotFoundError, UserAlreadyExistsError, CannotDeleteAdminError
**Top-level Functions** (4): __init__, __init__, __init__, __init__

## Detailed Component Breakdown

### Class: `AdminException`

Methods (1): __init__

### Class: `UserNotFoundError`

Methods (1): __init__

### Class: `UserAlreadyExistsError`

Methods (1): __init__

### Class: `CannotDeleteAdminError`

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

- Potential test files: `admin/server/exceptions_test.py`, `admin/server/exceptions.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [exceptions.py_kw.md](./exceptions.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.114673*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
