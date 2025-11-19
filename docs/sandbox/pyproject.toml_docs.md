# Documentation: pyproject.toml

**Path**: `sandbox/pyproject.toml`  
**Lines**: 29  
**Size**: 513 bytes  
**Type**: .toml  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```toml
[project]
name = "gvisor-sandbox"
version = "0.1.0"
description = "Add your description here"
readme = "README.md"
requires-python = ">=3.10"
dependencies = [
    "fastapi>=0.115.12",
    "httpx>=0.28.1",
    "pydantic>=2.11.4",
    "requests>=2.32.3",
    "slowapi>=0.1.9",
    "uvicorn>=0.34.2",
]

[[tool.uv.index]]
url = "https://pypi.tuna.tsinghua.edu.cn/simple"

[dependency-groups]
dev = [
    "basedpyright>=1.29.1",
]

[tool.ruff]
line-length = 200

[tool.ruff.lint]
extend-select = ["C4", "SIM", "TCH"]

```

## Overview

File with 29 lines and 513 bytes.

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `sandbox/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_pyproject.toml`, `pyproject_test.toml`