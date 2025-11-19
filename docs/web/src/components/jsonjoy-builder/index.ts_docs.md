# File Documentation: index.ts

## File Metadata
- **Path**: `web/src/components/jsonjoy-builder/index.ts`
- **Type**: TypeScript Source Code
- **Size**: 948 bytes (0.93 KB)
- **Lines**: 32
- **Words**: 96
- **Characters**: 948
- **Last Modified**: 2025-11-19T02:13:24.428584
- **Extension**: `.ts`

## Original Source

```typescript
// https://github.com/lovasoa/jsonjoy-builder v0.1.0
// exports for public API

import JsonSchemaEditor, {
  type JsonSchemaEditorProps,
} from './components/schema-editor/json-schema-editor';
import JsonSchemaVisualizer, {
  type JsonSchemaVisualizerProps,
} from './components/schema-editor/json-schema-visualizer';
import SchemaVisualEditor, {
  type SchemaVisualEditorProps,
} from './components/schema-editor/schema-visual-editor';

export * from './i18n/locales/de';
export * from './i18n/locales/en';
export * from './i18n/translation-context';
export * from './i18n/translation-keys';

export * from './components/features/json-validator';
export * from './components/features/schema-inferencer';

export {
  JsonSchemaEditor,
  JsonSchemaVisualizer,
  SchemaVisualEditor,
  type JsonSchemaEditorProps,
  type JsonSchemaVisualizerProps,
  type SchemaVisualEditorProps,
};

export type { JSONSchema, baseSchema } from './types/json-schema';

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/components/jsonjoy-builder/index.ts`.

## Structure Analysis

**Exports** (1): type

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

- Potential test files: `web/src/components/jsonjoy-builder/index.ts`, `web/src/components/jsonjoy-builder/index.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [index.ts_kw.md](./index.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.186991*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
