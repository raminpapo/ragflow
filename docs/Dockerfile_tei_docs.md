# File Documentation: Dockerfile_tei

## File Metadata
- **Path**: `Dockerfile_tei`
- **Type**: Text File ()
- **Size**: 985 bytes (0.96 KB)
- **Lines**: 15
- **Words**: 154
- **Characters**: 985
- **Last Modified**: 2025-11-19T02:13:23.655575
- **Extension**: ``

## Original Source

```
FROM ghcr.io/huggingface/text-embeddings-inference:cpu-1.8

# uv tool install huggingface_hub
# hf download --local-dir tei_data/BAAI/bge-small-en-v1.5 BAAI/bge-small-en-v1.5
# hf download --local-dir tei_data/BAAI/bge-m3 BAAI/bge-m3
# hf download --local-dir tei_data/Qwen/Qwen3-Embedding-0.6B Qwen/Qwen3-Embedding-0.6B
COPY tei_data /data

# curl -X POST http://localhost:6380/embed -H "Content-Type: application/json" -d '{"inputs": "Hello, world! This is a test sentence."}'
# curl -X POST http://tei:80/embed -H "Content-Type: application/json" -d '{"inputs": "Hello, world! This is a test sentence."}'
# [[-0.058816575,0.019564206,0.026697718,...]]

# curl -X POST http://localhost:6380/v1/embeddings -H "Content-Type: application/json" -d '{"input": "Hello, world! This is a test sentence."}'
# {"object":"list","data":[{"object":"embedding","embedding":[-0.058816575,0.019564206,...],"index":0}],"model":"BAAI/bge-small-en-v1.5","usage":{"prompt_tokens":12,"total_tokens":12}}

```

## High-Level Overview

This is a Text File () located at `Dockerfile_tei`.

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

- Potential test files: `Dockerfile_tei`, `Dockerfile_tei`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [Dockerfile_tei_kw.md](./Dockerfile_tei_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.065164*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
