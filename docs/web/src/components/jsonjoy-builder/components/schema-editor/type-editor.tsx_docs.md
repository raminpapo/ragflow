# File Documentation: type-editor.tsx

## File Metadata
- **Path**: `web/src/components/jsonjoy-builder/components/schema-editor/type-editor.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,373 bytes (2.32 KB)
- **Lines**: 92
- **Words**: 185
- **Characters**: 2,373
- **Last Modified**: 2025-11-19T02:13:24.420584
- **Extension**: `.tsx`

## Original Source

```tsx
import { lazy, Suspense } from 'react';
import type {
  JSONSchema,
  ObjectJSONSchema,
  SchemaType,
} from '../../types/json-schema';
import { withObjectSchema } from '../../types/json-schema';
import type { ValidationTreeNode } from '../../types/validation';

// Lazy load specific type editors to avoid circular dependencies
const StringEditor = lazy(() => import('./types/string-editor'));
const NumberEditor = lazy(() => import('./types/number-editor'));
const BooleanEditor = lazy(() => import('./types/boolean-editor'));
const ObjectEditor = lazy(() => import('./types/object-editor'));
const ArrayEditor = lazy(() => import('./types/array-editor'));

export interface TypeEditorProps {
  schema: JSONSchema;
  validationNode: ValidationTreeNode | undefined;
  onChange: (schema: ObjectJSONSchema) => void;
  depth?: number;
}

const TypeEditor: React.FC<TypeEditorProps> = ({
  schema,
  validationNode,
  onChange,
  depth = 0,
}) => {
  const type = withObjectSchema(
    schema,
    (s) => (s.type || 'object') as SchemaType,
    'string' as SchemaType,
  );

  return (
    <Suspense fallback={<div>Loading editor...</div>}>
      {type === 'string' && (
        <StringEditor
          schema={schema}
          onChange={onChange}
          depth={depth}
          validationNode={validationNode}
        />
      )}
      {type === 'number' && (
        <NumberEditor
          schema={schema}
          onChange={onChange}
          depth={depth}
          validationNode={validationNode}
        />
      )}
      {type === 'integer' && (
        <NumberEditor
          schema={schema}
          onChange={onChange}
          depth={depth}
          validationNode={validationNode}
          integer
        />
      )}
      {type === 'boolean' && (
        <BooleanEditor
          schema={schema}
          onChange={onChange}
          depth={depth}
          validationNode={validationNode}
        />
      )}
      {type === 'object' && (
        <ObjectEditor
          schema={schema}
          onChange={onChange}
          depth={depth}
          validationNode={validationNode}
        />
      )}
      {type === 'array' && (
        <ArrayEditor
          schema={schema}
          onChange={onChange}
          depth={depth}
          validationNode={validationNode}
        />
      )}
    </Suspense>
  );
};

export default TypeEditor;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/jsonjoy-builder/components/schema-editor/type-editor.tsx`.

## Structure Analysis

**Exports** (2): interface, TypeEditor
**Imports** (3): react, ../../types/json-schema, ../../types/validation

## Detailed Component Breakdown

### Component/Function: `StringEditor`

### Component/Function: `NumberEditor`

### Component/Function: `BooleanEditor`

### Component/Function: `ObjectEditor`

### Component/Function: `ArrayEditor`


## Dependencies & Imports

- `../../types/json-schema`
- `../../types/validation`
- `react`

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

- Potential test files: `web/src/components/jsonjoy-builder/components/schema-editor/type-editor.tsx`, `web/src/components/jsonjoy-builder/components/schema-editor/type-editor.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [type-editor.tsx_kw.md](./type-editor.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.123602*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
