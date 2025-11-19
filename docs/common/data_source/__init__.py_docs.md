# File Documentation: __init__.py

## File Metadata
- **Path**: `common/data_source/__init__.py`
- **Type**: Python Source Code
- **Size**: 1,460 bytes (1.43 KB)
- **Lines**: 51
- **Words**: 98
- **Characters**: 1,460
- **Last Modified**: 2025-11-19T02:13:23.741576
- **Extension**: `.py`

## Original Source

```python

"""
Thanks to https://github.com/onyx-dot-app/onyx
"""

from .blob_connector import BlobStorageConnector
from .slack_connector import SlackConnector
from .gmail_connector import GmailConnector
from .notion_connector import NotionConnector
from .confluence_connector import ConfluenceConnector
from .discord_connector import DiscordConnector
from .dropbox_connector import DropboxConnector
from .google_drive.connector import GoogleDriveConnector
from .jira.connector import JiraConnector
from .sharepoint_connector import SharePointConnector
from .teams_connector import TeamsConnector
from .config import BlobType, DocumentSource
from .models import Document, TextSection, ImageSection, BasicExpertInfo
from .exceptions import (
    ConnectorMissingCredentialError,
    ConnectorValidationError,
    CredentialExpiredError,
    InsufficientPermissionsError,
    UnexpectedValidationError
)

__all__ = [
    "BlobStorageConnector",
    "SlackConnector",
    "GmailConnector",
    "NotionConnector",
    "ConfluenceConnector",
    "DiscordConnector",
    "DropboxConnector",
    "GoogleDriveConnector",
    "JiraConnector",
    "SharePointConnector",
    "TeamsConnector",
    "BlobType",
    "DocumentSource",
    "Document",
    "TextSection",
    "ImageSection",
    "BasicExpertInfo",
    "ConnectorMissingCredentialError",
    "ConnectorValidationError",
    "CredentialExpiredError",
    "InsufficientPermissionsError",
    "UnexpectedValidationError"
]

```

## High-Level Overview

This is a Python Source Code located at `common/data_source/__init__.py`.

## Structure Analysis

Structure analysis not available for this file type.

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `BlobStorageConnector`
- `BlobType`
- `ConfluenceConnector`
- `DiscordConnector`
- `Document`
- `DropboxConnector`
- `GmailConnector`
- `GoogleDriveConnector`
- `JiraConnector`
- `NotionConnector`
- `SharePointConnector`
- `SlackConnector`
- `TeamsConnector`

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

- Potential test files: `common/data_source/__init___test.py`, `common/data_source/__init__.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

22 keywords identified. See [__init__.py_kw.md](./__init__.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.711068*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
