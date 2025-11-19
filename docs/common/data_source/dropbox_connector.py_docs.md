# File Documentation: dropbox_connector.py

## File Metadata
- **Path**: `common/data_source/dropbox_connector.py`
- **Type**: Python Source Code
- **Size**: 3,271 bytes (3.19 KB)
- **Lines**: 79
- **Words**: 298
- **Characters**: 3,271
- **Last Modified**: 2025-11-19T02:13:23.743576
- **Extension**: `.py`

## Original Source

```python
"""Dropbox connector"""

from typing import Any

from dropbox import Dropbox
from dropbox.exceptions import ApiError, AuthError

from common.data_source.config import INDEX_BATCH_SIZE
from common.data_source.exceptions import ConnectorValidationError, InsufficientPermissionsError, ConnectorMissingCredentialError
from common.data_source.interfaces import LoadConnector, PollConnector, SecondsSinceUnixEpoch


class DropboxConnector(LoadConnector, PollConnector):
    """Dropbox connector for accessing Dropbox files and folders"""

    def __init__(self, batch_size: int = INDEX_BATCH_SIZE) -> None:
        self.batch_size = batch_size
        self.dropbox_client: Dropbox | None = None

    def load_credentials(self, credentials: dict[str, Any]) -> dict[str, Any] | None:
        """Load Dropbox credentials"""
        try:
            access_token = credentials.get("dropbox_access_token")
            if not access_token:
                raise ConnectorMissingCredentialError("Dropbox access token is required")
            
            self.dropbox_client = Dropbox(access_token)
            return None
        except Exception as e:
            raise ConnectorMissingCredentialError(f"Dropbox: {e}")

    def validate_connector_settings(self) -> None:
        """Validate Dropbox connector settings"""
        if not self.dropbox_client:
            raise ConnectorMissingCredentialError("Dropbox")
        
        try:
            # Test connection by getting current account info
            self.dropbox_client.users_get_current_account()
        except (AuthError, ApiError) as e:
            if "invalid_access_token" in str(e).lower():
                raise InsufficientPermissionsError("Invalid Dropbox access token")
            else:
                raise ConnectorValidationError(f"Dropbox validation error: {e}")

    def _download_file(self, path: str) -> bytes:
        """Download a single file from Dropbox."""
        if self.dropbox_client is None:
            raise ConnectorMissingCredentialError("Dropbox")
        _, resp = self.dropbox_client.files_download(path)
        return resp.content

    def _get_shared_link(self, path: str) -> str:
        """Create a shared link for a file in Dropbox."""
        if self.dropbox_client is None:
            raise ConnectorMissingCredentialError("Dropbox")
        
        try:
            # Try to get existing shared links first
            shared_links = self.dropbox_client.sharing_list_shared_links(path=path)
            if shared_links.links:
                return shared_links.links[0].url
            
            # Create a new shared link
            link_settings = self.dropbox_client.sharing_create_shared_link_with_settings(path)
            return link_settings.url
        except Exception:
            # Fallback to basic link format
            return f"https://www.dropbox.com/home{path}"

    def poll_source(self, start: SecondsSinceUnixEpoch, end: SecondsSinceUnixEpoch) -> Any:
        """Poll Dropbox for recent file changes"""
        # Simplified implementation - in production this would handle actual polling
        return []

    def load_from_state(self) -> Any:
        """Load files from Dropbox state"""
        # Simplified implementation
        return []
```

## High-Level Overview

This is a Python Source Code located at `common/data_source/dropbox_connector.py`.

Contains 1 class(es) and 7 function(s)/method(s).

## Structure Analysis

**Classes** (1): DropboxConnector
**Top-level Functions** (7): __init__, load_credentials, validate_connector_settings, _download_file, _get_shared_link, poll_source, load_from_state

## Detailed Component Breakdown

### Class: `DropboxConnector`

Methods (7): __init__, load_credentials, validate_connector_settings, _download_file, _get_shared_link, poll_source, load_from_state


## Dependencies & Imports

- `common.data_source.config`
- `common.data_source.exceptions`
- `common.data_source.interfaces`
- `dropbox.exceptions`
- `dropbox`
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

- Potential test files: `common/data_source/dropbox_connector_test.py`, `common/data_source/dropbox_connector.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

22 keywords identified. See [dropbox_connector.py_kw.md](./dropbox_connector.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.739141*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
