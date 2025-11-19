# File Documentation: resource.py

## File Metadata
- **Path**: `common/data_source/google_util/resource.py`
- **Type**: Python Source Code
- **Size**: 3,963 bytes (3.87 KB)
- **Lines**: 121
- **Words**: 368
- **Characters**: 3,963
- **Last Modified**: 2025-11-19T02:13:23.749576
- **Extension**: `.py`

## Original Source

```python
import logging
from collections.abc import Callable
from typing import Any

from google.auth.exceptions import RefreshError  # type: ignore
from google.oauth2.credentials import Credentials as OAuthCredentials  # type: ignore  # type: ignore
from google.oauth2.service_account import Credentials as ServiceAccountCredentials  # type: ignore  # type: ignore
from googleapiclient.discovery import (
    Resource,  # type: ignore
    build,  # type: ignore
)


class GoogleDriveService(Resource):
    pass


class GoogleDocsService(Resource):
    pass


class AdminService(Resource):
    pass


class GmailService(Resource):
    pass


class RefreshableDriveObject:
    """
    Running Google drive service retrieval functions
    involves accessing methods of the service object (ie. files().list())
    which can raise a RefreshError if the access token is expired.
    This class is a wrapper that propagates the ability to refresh the access token
    and retry the final retrieval function until execute() is called.
    """

    def __init__(
        self,
        call_stack: Callable[[ServiceAccountCredentials | OAuthCredentials], Any],
        creds: ServiceAccountCredentials | OAuthCredentials,
        creds_getter: Callable[..., ServiceAccountCredentials | OAuthCredentials],
    ):
        self.call_stack = call_stack
        self.creds = creds
        self.creds_getter = creds_getter

    def __getattr__(self, name: str) -> Any:
        if name == "execute":
            return self.make_refreshable_execute()
        return RefreshableDriveObject(
            lambda creds: getattr(self.call_stack(creds), name),
            self.creds,
            self.creds_getter,
        )

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        return RefreshableDriveObject(
            lambda creds: self.call_stack(creds)(*args, **kwargs),
            self.creds,
            self.creds_getter,
        )

    def make_refreshable_execute(self) -> Callable:
        def execute(*args: Any, **kwargs: Any) -> Any:
            try:
                return self.call_stack(self.creds).execute(*args, **kwargs)
            except RefreshError as e:
                logging.warning(f"RefreshError, going to attempt a creds refresh and retry: {e}")
                # Refresh the access token
                self.creds = self.creds_getter()
                return self.call_stack(self.creds).execute(*args, **kwargs)

        return execute


def _get_google_service(
    service_name: str,
    service_version: str,
    creds: ServiceAccountCredentials | OAuthCredentials,
    user_email: str | None = None,
) -> GoogleDriveService | GoogleDocsService | AdminService | GmailService:
    service: Resource
    if isinstance(creds, ServiceAccountCredentials):
        # NOTE: https://developers.google.com/identity/protocols/oauth2/service-account#error-codes
        creds = creds.with_subject(user_email)
        service = build(service_name, service_version, credentials=creds)
    elif isinstance(creds, OAuthCredentials):
        service = build(service_name, service_version, credentials=creds)

    return service


def get_google_docs_service(
    creds: ServiceAccountCredentials | OAuthCredentials,
    user_email: str | None = None,
) -> GoogleDocsService:
    return _get_google_service("docs", "v1", creds, user_email)


def get_drive_service(
    creds: ServiceAccountCredentials | OAuthCredentials,
    user_email: str | None = None,
) -> GoogleDriveService:
    return _get_google_service("drive", "v3", creds, user_email)


def get_admin_service(
    creds: ServiceAccountCredentials | OAuthCredentials,
    user_email: str | None = None,
) -> AdminService:
    return _get_google_service("admin", "directory_v1", creds, user_email)


def get_gmail_service(
    creds: ServiceAccountCredentials | OAuthCredentials,
    user_email: str | None = None,
) -> GmailService:
    return _get_google_service("gmail", "v1", creds, user_email)

```

## High-Level Overview

This is a Python Source Code located at `common/data_source/google_util/resource.py`.

Contains 5 class(es) and 10 function(s)/method(s).

## Structure Analysis

**Classes** (5): GoogleDriveService, GoogleDocsService, AdminService, GmailService, RefreshableDriveObject
**Top-level Functions** (10): __init__, __getattr__, __call__, make_refreshable_execute, execute, _get_google_service, get_google_docs_service, get_drive_service, get_admin_service, get_gmail_service

## Detailed Component Breakdown

### Class: `GoogleDriveService`

### Class: `GoogleDocsService`

### Class: `AdminService`

### Class: `GmailService`

### Class: `RefreshableDriveObject`

Methods (5): __init__, __getattr__, __call__, make_refreshable_execute, execute


## Dependencies & Imports

- `collections.abc`
- `google.auth.exceptions`
- `google.oauth2.credentials`
- `google.oauth2.service_account`
- `googleapiclient.discovery`
- `logging`
- `typing`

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

- Potential test files: `common/data_source/google_util/resource_test.py`, `common/data_source/google_util/resource.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

24 keywords identified. See [resource.py_kw.md](./resource.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.788510*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
