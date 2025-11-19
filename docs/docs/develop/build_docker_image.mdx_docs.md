# File Documentation: build_docker_image.mdx

## File Metadata
- **Path**: `docs/develop/build_docker_image.mdx`
- **Type**: Text File (.mdx)
- **Size**: 2,359 bytes (2.30 KB)
- **Lines**: 62
- **Words**: 375
- **Characters**: 2,356
- **Last Modified**: 2025-11-19T02:13:23.782577
- **Extension**: `.mdx`

## Original Source

```
---
sidebar_position: 1
slug: /build_docker_image
---

# Build RAGFlow Docker image
import Tabs from '@theme/Tabs';
import TabItem from '@theme/TabItem';

A guide explaining how to build a RAGFlow Docker image from its source code. By following this guide, you'll be able to create a local Docker image that can be used for development, debugging, or testing purposes.

## Target Audience

- Developers who have added new features or modified the existing code and require a Docker image to view and debug their changes.
- Developers seeking to build a RAGFlow Docker image for an ARM64 platform.
- Testers aiming to explore the latest features of RAGFlow in a Docker image.

## Prerequisites

- CPU &ge; 4 cores
- RAM &ge; 16 GB
- Disk &ge; 50 GB
- Docker &ge; 24.0.0 & Docker Compose &ge; v2.26.1

## Build a Docker image

This image is approximately 2 GB in size and relies on external LLM and embedding services.

:::danger IMPORTANT
- While we also test RAGFlow on ARM64 platforms, we do not maintain RAGFlow Docker images for ARM. However, you can build an image yourself on a `linux/arm64` or `darwin/arm64` host machine as well.
- For ARM64 platforms, please upgrade the `xgboost` version in **pyproject.toml** to `1.6.0` and ensure **unixODBC** is properly installed.
:::

```bash
git clone https://github.com/infiniflow/ragflow.git
cd ragflow/
uv run download_deps.py
docker build -f Dockerfile.deps -t infiniflow/ragflow_deps .
docker build -f Dockerfile -t infiniflow/ragflow:nightly .
```

## Launch a RAGFlow Service from Docker for MacOS

After building the infiniflow/ragflow:nightly image, you are ready to launch a fully-functional RAGFlow service with all the required components, such as Elasticsearch, MySQL, MinIO, Redis, and more.

## Example: Apple M2 Pro (Sequoia)

1. Edit Docker Compose Configuration

Open the `docker/.env` file. Find the `RAGFLOW_IMAGE` setting and change the image reference from `infiniflow/ragflow:v0.22.1` to `infiniflow/ragflow:nightly` to use the pre-built image.


2. Launch the Service

```bash
cd docker
$ docker compose -f docker-compose-macos.yml up -d
```

3. Access the RAGFlow Service

Once the setup is complete, open your web browser and navigate to http://127.0.0.1 or your server's \<IP_ADDRESS\>; (the default port is \<PORT\> = 80). You will be directed to the RAGFlow welcome page. Enjoy!🍻
```

## High-Level Overview

This is a Text File (.mdx) located at `docs/develop/build_docker_image.mdx`.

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

- Potential test files: `docs/develop/build_docker_image.mdx`, `docs/develop/build_docker_image.mdx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

1 keywords identified. See [build_docker_image.mdx_kw.md](./build_docker_image.mdx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.206741*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
