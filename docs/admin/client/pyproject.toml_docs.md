# File Documentation: pyproject.toml

## File Metadata
- **Path**: `admin/client/pyproject.toml`
- **Type**: TOML Configuration
- **Size**: 668 bytes (0.65 KB)
- **Lines**: 25
- **Words**: 97
- **Characters**: 668
- **Last Modified**: 2025-11-19T02:13:23.660575
- **Extension**: `.toml`

## Original Source

```toml
[project]
name = "ragflow-cli"
version = "0.22.1"
description = "Admin Service's client of [RAGFlow](https://github.com/infiniflow/ragflow). The Admin Service provides user management and system monitoring. "
authors = [{ name = "Lynn", email = "lynn_inf@hotmail.com" }]
license = { text = "Apache License, Version 2.0" }
readme = "README.md"
requires-python = ">=3.10,<3.13"
dependencies = [
    "requests>=2.30.0,<3.0.0",
    "beartype>=0.18.5,<0.19.0",
    "pycryptodomex>=3.10.0",
    "lark>=1.1.0",
]

[dependency-groups]
test = [
    "pytest>=8.3.5",
    "requests>=2.32.3",
    "requests-toolbelt>=1.0.0",
]

[project.scripts]
ragflow-cli = "admin_client:main"

```

## High-Level Overview

This is a TOML Configuration located at `admin/client/pyproject.toml`.

## Structure Analysis

Structure analysis not available for this file type.

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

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

- Potential test files: `admin/client/pyproject.toml`, `admin/client/pyproject.toml`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [pyproject.toml_kw.md](./pyproject.toml_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.104435*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
