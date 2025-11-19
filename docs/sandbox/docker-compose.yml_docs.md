# File Documentation: docker-compose.yml

## File Metadata
- **Path**: `sandbox/docker-compose.yml`
- **Type**: YAML Configuration
- **Size**: 1,089 bytes (1.06 KB)
- **Lines**: 33
- **Words**: 96
- **Characters**: 1,089
- **Last Modified**: 2025-11-19T02:13:23.918578
- **Extension**: `.yml`

## Original Source

```yaml
services:
  sandbox-executor-manager:
    build:
      context: ./executor_manager
      dockerfile: Dockerfile
    image: sandbox-executor-manager:latest
    runtime: runc
    privileged: true
    ports:
      - "${EXECUTOR_PORT:-9385}:9385"
    volumes:
      - /var/run/docker.sock:/var/run/docker.sock
    networks:
      - sandbox-network
    restart: always
    security_opt:
      - no-new-privileges:true
    environment:
      - SANDBOX_EXECUTOR_MANAGER_POOL_SIZE=${SANDBOX_EXECUTOR_MANAGER_POOL_SIZE:-5}
      - SANDBOX_BASE_PYTHON_IMAGE=${SANDBOX_BASE_PYTHON_IMAGE-sandbox-base-python:latest}
      - SANDBOX_BASE_NODEJS_IMAGE=${SANDBOX_BASE_NODEJS_IMAGE-sandbox-base-nodejs:latest}
      - SANDBOX_ENABLE_SECCOMP=${SANDBOX_ENABLE_SECCOMP:-false}
      - SANDBOX_MAX_MEMORY=${SANDBOX_MAX_MEMORY:-256m} # b, k, m, g
      - SANDBOX_TIMEOUT=${SANDBOX_TIMEOUT:-10s} # s, m, 1m30s
    healthcheck:
      test: ["CMD-SHELL", "curl --fail http://localhost:9385/healthz || exit 1"]
      interval: 10s
      timeout: 5s
      retries: 5
networks:
  sandbox-network:
    driver: bridge

```

## High-Level Overview

This is a YAML Configuration located at `sandbox/docker-compose.yml`.

## Structure Analysis

**Configuration File**: Contains structured data/configuration.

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

- Potential test files: `sandbox/docker-compose.yml`, `sandbox/docker-compose.yml`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [docker-compose.yml_kw.md](./docker-compose.yml_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:09.908894*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
