# File Documentation: Dockerfile

## File Metadata
- **Path**: `sandbox/executor_manager/Dockerfile`
- **Type**: Text File ()
- **Size**: 726 bytes (0.71 KB)
- **Lines**: 24
- **Words**: 125
- **Characters**: 726
- **Last Modified**: 2025-11-19T02:13:23.919578
- **Extension**: ``

## Original Source

```
FROM python:3.11-slim-bookworm

RUN grep -rl 'deb.debian.org' /etc/apt/ | xargs sed -i 's|http[s]*://deb.debian.org|https://mirrors.tuna.tsinghua.edu.cn|g' && \
    apt-get update && \
    apt-get install -y curl gcc && \
    rm -rf /var/lib/apt/lists/*

RUN curl -fsSL https://mirrors.aliyun.com/docker-ce/linux/static/stable/x86_64/docker-24.0.7.tgz -o docker.tgz && \
    tar -xzf docker.tgz && \
    mv docker/docker /usr/bin/docker && \
    rm -rf docker docker.tgz

COPY --from=ghcr.io/astral-sh/uv:0.7.5 /uv /uvx /bin/
ENV UV_INDEX_URL=https://pypi.tuna.tsinghua.edu.cn/simple


WORKDIR /app
COPY . .

RUN uv pip install --system -r requirements.txt

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "9385"]


```

## High-Level Overview

This is a Text File () located at `sandbox/executor_manager/Dockerfile`.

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

- Potential test files: `sandbox/executor_manager/Dockerfile`, `sandbox/executor_manager/Dockerfile`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [Dockerfile_kw.md](./Dockerfile_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:09.910535*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
