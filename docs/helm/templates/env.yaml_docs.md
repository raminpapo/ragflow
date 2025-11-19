# File Documentation: env.yaml

## File Metadata
- **Path**: `helm/templates/env.yaml`
- **Type**: YAML Configuration
- **Size**: 2,303 bytes (2.25 KB)
- **Lines**: 54
- **Words**: 246
- **Characters**: 2,303
- **Last Modified**: 2025-11-19T02:13:23.814577
- **Extension**: `.yaml`

## Original Source

```yaml
{{- /*
TODO: Split env vars into separate secrets so that each pod
      only gets passed the secrets it really needs.
*/}}
apiVersion: v1
kind: Secret
metadata:
  name: {{ include "ragflow.fullname" . }}-env-config
type: Opaque
stringData:
  {{- range $key, $val := .Values.env }}
  {{- if $val }}
  {{ $key }}: {{ quote $val }}
  {{- end }}
  {{- end }}
  {{- /*
  Use host names derived from internal cluster DNS
  */}}
  REDIS_HOST: {{ printf "%s-redis.%s.svc" (include "ragflow.fullname" .) .Release.Namespace }}
  MYSQL_HOST: {{ printf "%s-mysql.%s.svc" (include "ragflow.fullname" .) .Release.Namespace }}
  MINIO_HOST: {{ printf "%s-minio.%s.svc" (include "ragflow.fullname" .) .Release.Namespace }}
  {{- /*
  Fail if passwords are not provided in release values
  */}}
  REDIS_PASSWORD: {{ .Values.env.REDIS_PASSWORD | required "REDIS_PASSWORD is required" }}
  {{- /*
  NOTE: MySQL uses MYSQL_ROOT_PASSWORD env var but Ragflow container expects
  MYSQL_PASSWORD so we need to define both as the same value here.
  */}}
  {{- with .Values.env.MYSQL_PASSWORD | required "MYSQL_PASSWORD is required" }}
  MYSQL_PASSWORD: {{ . }}
  MYSQL_ROOT_PASSWORD: {{ . }}
  {{- end }}
  {{- with .Values.env.MINIO_PASSWORD | required "MINIO_PASSWORD is required" }}
  MINIO_PASSWORD: {{ . }}
  MINIO_ROOT_PASSWORD: {{ . }}
  {{- end }}
  {{- /*
  Only provide env vars for enabled doc engine
  */}}
  {{- if eq .Values.env.DOC_ENGINE "elasticsearch" }}
  ES_HOST: {{ printf "%s-es.%s.svc" (include "ragflow.fullname" .) .Release.Namespace }}
  ELASTIC_PASSWORD: {{ .Values.env.ELASTIC_PASSWORD | required "ELASTIC_PASSWORD is required" }}
  {{- else if eq .Values.env.DOC_ENGINE "infinity" }}
  INFINITY_HOST: {{ printf "%s-infinity.%s.svc" (include "ragflow.fullname" .) .Release.Namespace }}
  {{- else if eq .Values.env.DOC_ENGINE "opensearch" }}
  OS_HOST: {{ printf "%s-opensearch.%s.svc" (include "ragflow.fullname" .) .Release.Namespace }}
  OS_PORT: "9201"
  OPENSEARCH_PASSWORD: {{ .Values.env.OPENSEARCH_PASSWORD | required "OPENSEARCH_PASSWORD is required" }}
  OPENSEARCH_INITIAL_ADMIN_PASSWORD: {{ .Values.env.OPENSEARCH_PASSWORD | required "OPENSEARCH_PASSWORD is required" }}
  {{- else }}
  {{ fail "env.DOC_ENGINE must be either 'elasticsearch', 'opensearch' or 'infinity'" }}
  {{- end }}

```

## High-Level Overview

This is a YAML Configuration located at `helm/templates/env.yaml`.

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

⚠️ **Security**: This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper handling.
📝 **Note**: Contains TODO/FIXME comments indicating pending work.

## Related Files

- Potential test files: `helm/templates/env.yaml`, `helm/templates/env.yaml`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [env.yaml_kw.md](./env.yaml_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.465099*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
