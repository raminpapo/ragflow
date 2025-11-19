# File Documentation: docker-compose-macos.yml

## File Metadata
- **Path**: `docker/docker-compose-macos.yml`
- **Type**: YAML Configuration
- **Size**: 1,568 bytes (1.53 KB)
- **Lines**: 47
- **Words**: 184
- **Characters**: 1,568
- **Last Modified**: 2025-11-19T02:13:23.778577
- **Extension**: `.yml`

## Original Source

```yaml
include:
  - ./docker-compose-base.yml

services:
  ragflow:
    platform: linux/amd64
    depends_on:
      mysql:
        condition: service_healthy
    build:
      context: ../
      dockerfile: Dockerfile
    ports:
      - ${SVR_HTTP_PORT}:9380
      - 80:80
      - 443:443
    volumes:
      - ./ragflow-logs:/ragflow/logs
      - ./nginx/ragflow.conf:/etc/nginx/conf.d/ragflow.conf
      - ./nginx/proxy.conf:/etc/nginx/proxy.conf
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf
    env_file: .env
    networks:
      - ragflow
    restart: on-failure
    # https://docs.docker.com/engine/daemon/prometheus/#create-a-prometheus-configuration
    # If you're using Docker Desktop, the --add-host flag is optional. This flag makes sure that the host's internal IP gets exposed to the Prometheus container.
    extra_hosts:
      - "host.docker.internal:host-gateway"
  # executor:
  #   depends_on:
  #     mysql:
  #       condition: service_healthy
  #   image: ${RAGFLOW_IMAGE}
  #   volumes:
  #     - ./ragflow-logs:/ragflow/logs
  #     - ./nginx/ragflow.conf:/etc/nginx/conf.d/ragflow.conf
  #   env_file: .env
  #   entrypoint: "/ragflow/entrypoint_task_executor.sh 1 3"
  #   networks:
  #     - ragflow
  #   restart: on-failure
  #   # https://docs.docker.com/engine/daemon/prometheus/#create-a-prometheus-configuration
  #   # If you're using Docker Desktop, the --add-host flag is optional. This flag makes sure that the host's internal IP gets exposed to the Prometheus container.
  #   extra_hosts:
  #     - "host.docker.internal:host-gateway"

```

## High-Level Overview

This is a YAML Configuration located at `docker/docker-compose-macos.yml`.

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

- Potential test files: `docker/docker-compose-macos.yml`, `docker/docker-compose-macos.yml`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [docker-compose-macos.yml_kw.md](./docker-compose-macos.yml_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.176465*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
