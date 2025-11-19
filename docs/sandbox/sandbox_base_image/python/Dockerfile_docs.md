# File Documentation: Dockerfile

## File Metadata
- **Path**: `sandbox/sandbox_base_image/python/Dockerfile`
- **Type**: Text File ()
- **Size**: 455 bytes (0.44 KB)
- **Lines**: 16
- **Words**: 76
- **Characters**: 455
- **Last Modified**: 2025-11-19T02:13:23.951579
- **Extension**: ``

## Original Source

```
FROM python:3.11-slim-bookworm

COPY --from=ghcr.io/astral-sh/uv:0.7.5 /uv /uvx /bin/
ENV UV_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple

COPY requirements.txt .

RUN grep -rl 'deb.debian.org' /etc/apt/ | xargs sed -i 's|http[s]*://deb.debian.org|https://mirrors.tuna.tsinghua.edu.cn|g' && \
    apt-get update && \
    apt-get install -y curl gcc && \
    uv pip install --system -r requirements.txt

WORKDIR /workspace

CMD ["sleep", "infinity"]

```

## High-Level Overview

This is a Text File () located at `sandbox/sandbox_base_image/python/Dockerfile`.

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

- Potential test files: `sandbox/sandbox_base_image/python/Dockerfile`, `sandbox/sandbox_base_image/python/Dockerfile`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [Dockerfile_kw.md](./Dockerfile_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:09.962592*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
