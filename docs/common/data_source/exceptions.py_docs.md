# File Documentation: exceptions.py

## File Metadata
- **Path**: `common/data_source/exceptions.py`
- **Type**: Python Source Code
- **Size**: 686 bytes (0.67 KB)
- **Lines**: 30
- **Words**: 53
- **Characters**: 686
- **Last Modified**: 2025-11-19T02:13:23.743576
- **Extension**: `.py`

## Original Source

```python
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

## High-Level Overview

This is a Python Source Code located at `common/data_source/exceptions.py`.

Contains 6 class(es) and 1 function(s)/method(s).

## Structure Analysis

**Classes** (6): ConnectorMissingCredentialError, ConnectorValidationError, CredentialExpiredError, InsufficientPermissionsError, UnexpectedValidationError, RateLimitTriedTooManyTimesError
**Top-level Functions** (1): __init__

## Detailed Component Breakdown

### Class: `ConnectorMissingCredentialError`

Methods (1): __init__

### Class: `ConnectorValidationError`

### Class: `CredentialExpiredError`

### Class: `InsufficientPermissionsError`

### Class: `UnexpectedValidationError`

### Class: `RateLimitTriedTooManyTimesError`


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

- Potential test files: `common/data_source/exceptions_test.py`, `common/data_source/exceptions.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [exceptions.py_kw.md](./exceptions.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.741051*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
