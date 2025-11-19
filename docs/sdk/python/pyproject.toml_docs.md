# File Documentation: pyproject.toml

## File Metadata
- **Path**: `sdk/python/pyproject.toml`
- **Type**: TOML Configuration
- **Size**: 899 bytes (0.88 KB)
- **Lines**: 32
- **Words**: 134
- **Characters**: 899
- **Last Modified**: 2025-11-19T02:13:23.954579
- **Extension**: `.toml`

## Original Source

```toml
[project]
name = "ragflow-sdk"
version = "0.22.1"
description = "Python client sdk of [RAGFlow](https://github.com/infiniflow/ragflow). RAGFlow is an open-source RAG (Retrieval-Augmented Generation) engine based on deep document understanding."
authors = [{ name = "Zhichang Yu", email = "yuzhichang@gmail.com" }]
license = { text = "Apache License, Version 2.0" }
readme = "README.md"
requires-python = ">=3.10,<3.13"
dependencies = ["requests>=2.30.0,<3.0.0", "beartype>=0.18.5,<0.19.0"]


[dependency-groups]
test = [
    "hypothesis>=6.131.9",
    "openpyxl>=3.1.5",
    "pillow>=11.1.0",
    "pytest>=8.3.5",
    "python-docx>=1.1.2",
    "python-pptx>=1.0.2",
    "reportlab>=4.3.1",
    "requests>=2.32.3",
    "requests-toolbelt>=1.0.0",
]


[tool.pytest.ini_options]
markers = [
    "p1: high priority test cases",
    "p2: medium priority test cases",
    "p3: low priority test cases",
]

```

## High-Level Overview

This is a TOML Configuration located at `sdk/python/pyproject.toml`.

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

- Potential test files: `sdk/python/pyproject.toml`, `sdk/python/pyproject.toml`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [pyproject.toml_kw.md](./pyproject.toml_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:09.988666*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
