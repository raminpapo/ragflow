# File Documentation: opensearch-config.yaml

## File Metadata
- **Path**: `helm/templates/opensearch-config.yaml`
- **Type**: YAML Configuration
- **Size**: 605 bytes (0.59 KB)
- **Lines**: 19
- **Words**: 73
- **Characters**: 605
- **Last Modified**: 2025-11-19T02:13:23.815577
- **Extension**: `.yaml`

## Original Source

```yaml
{{- if eq .Values.env.DOC_ENGINE "opensearch" -}}
apiVersion: v1
kind: ConfigMap
metadata:
  name: {{ include "ragflow.fullname" . }}-opensearch-config
data:
  node.name: opensearch01
  bootstrap.memory_lock: "false"
  discovery.type: single-node
  plugins.security.disabled: "false"
  plugins.security.ssl.http.enabled: "false"
  plugins.security.ssl.transport.enabled: "true"
  cluster.routing.allocation.disk.watermark.low: 5gb
  cluster.routing.allocation.disk.watermark.high: 3gb
  cluster.routing.allocation.disk.watermark.flood_stage: 2gb
  TZ: {{ .Values.env.TZ }}
  http.port: "9201"
{{- end -}}

```

## High-Level Overview

This is a YAML Configuration located at `helm/templates/opensearch-config.yaml`.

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

- Potential test files: `helm/templates/opensearch-config.yaml`, `helm/templates/opensearch-config.yaml`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

1 keywords identified. See [opensearch-config.yaml_kw.md](./opensearch-config.yaml_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.477547*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
