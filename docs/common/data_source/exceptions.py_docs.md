# Documentation: exceptions.py

**Path**: `common/data_source/exceptions.py`  
**Lines**: 30  
**Size**: 686 bytes  
**Type**: .py  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```py
"""Exception class definitions"""


class ConnectorMissingCredentialError(Exception):
    """Missing credentials exception"""
    def __init__(self, connector_name: str):
        super().__init__(f"Missing credentials for {connector_name}")


class ConnectorValidationError(Exception):
    """Connector validation exception"""
    pass


class CredentialExpiredError(Exception):
    """Credential expired exception"""
    pass


class InsufficientPermissionsError(Exception):
    """Insufficient permissions exception"""
    pass


class UnexpectedValidationError(Exception):
    """Unexpected validation exception"""
    pass

class RateLimitTriedTooManyTimesError(Exception):
    pass
```

## Overview

**Module Documentation**:
Exception class definitions

**Classes Defined** (6): ConnectorMissingCredentialError, ConnectorValidationError, CredentialExpiredError, InsufficientPermissionsError, UnexpectedValidationError, RateLimitTriedTooManyTimesError

**Functions Defined** (1): __init__


## Detailed Component Walkthrough

### Class: `ConnectorMissingCredentialError`

Missing credentials exception

**Methods**: __init__

### Class: `ConnectorValidationError`

Connector validation exception

### Class: `CredentialExpiredError`

Credential expired exception

### Class: `InsufficientPermissionsError`

Insufficient permissions exception

### Class: `UnexpectedValidationError`

Unexpected validation exception

### Class: `RateLimitTriedTooManyTimesError`

### Function: `__init__`

**Signature**: `__init__(self, connector_name: str)`


## Dependencies and Relationships


**Related Files in `common/data_source/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_exceptions.py`, `exceptions_test.py`

**Running tests**:
```bash
pytest common/data_source/exceptions.py
```