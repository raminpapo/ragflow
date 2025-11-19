# File Documentation: file_types.py

## File Metadata
- **Path**: `common/data_source/file_types.py`
- **Type**: Python Source Code
- **Size**: 1,079 bytes (1.05 KB)
- **Lines**: 40
- **Words**: 76
- **Characters**: 1,079
- **Last Modified**: 2025-11-19T02:13:23.743576
- **Extension**: `.py`

## Original Source

```python
PRESENTATION_MIME_TYPE = (
    "application/vnd.openxmlformats-officedocument.presentationml.presentation"
)

SPREADSHEET_MIME_TYPE = (
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)
WORD_PROCESSING_MIME_TYPE = (
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
)
PDF_MIME_TYPE = "application/pdf"


class UploadMimeTypes:
    IMAGE_MIME_TYPES = {"image/jpeg", "image/png", "image/webp"}
    CSV_MIME_TYPES = {"text/csv"}
    TEXT_MIME_TYPES = {
        "text/plain",
        "text/markdown",
        "text/x-markdown",
        "text/x-config",
        "text/tab-separated-values",
        "application/json",
        "application/xml",
        "text/xml",
        "application/x-yaml",
    }
    DOCUMENT_MIME_TYPES = {
        PDF_MIME_TYPE,
        WORD_PROCESSING_MIME_TYPE,
        PRESENTATION_MIME_TYPE,
        SPREADSHEET_MIME_TYPE,
        "message/rfc822",
        "application/epub+zip",
    }

    ALLOWED_MIME_TYPES = IMAGE_MIME_TYPES.union(
        TEXT_MIME_TYPES, DOCUMENT_MIME_TYPES, CSV_MIME_TYPES
    )

```

## High-Level Overview

This is a Python Source Code located at `common/data_source/file_types.py`.

Contains 1 class(es) and 0 function(s)/method(s).

## Structure Analysis

**Classes** (1): UploadMimeTypes

## Detailed Component Breakdown

### Class: `UploadMimeTypes`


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

- Potential test files: `common/data_source/file_types_test.py`, `common/data_source/file_types.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

1 keywords identified. See [file_types.py_kw.md](./file_types.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.742673*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
