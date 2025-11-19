# Documentation: index.ts

**Path**: `web/src/components/jsonjoy-builder/index.ts`  
**Lines**: 32  
**Size**: 948 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (3 total):
```typescript
import JsonSchemaEditor, {
import JsonSchemaVisualizer, {
import SchemaVisualEditor, {
```

**Type Definitions** (6): JsonSchemaEditorProps, JsonSchemaVisualizerProps, SchemaVisualEditorProps, JsonSchemaEditorProps, JsonSchemaVisualizerProps, SchemaVisualEditorProps


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `web/src/components/jsonjoy-builder/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.ts`, `index_test.ts`