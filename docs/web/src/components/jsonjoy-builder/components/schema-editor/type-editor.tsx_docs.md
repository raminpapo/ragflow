# Documentation: type-editor.tsx

**Path**: `web/src/components/jsonjoy-builder/components/schema-editor/type-editor.tsx`  
**Lines**: 92  
**Size**: 2373 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (9 total):
```typescript
import { lazy, Suspense } from 'react';
import type {
import { withObjectSchema } from '../../types/json-schema';
import type { ValidationTreeNode } from '../../types/validation';
const StringEditor = lazy(() => import('./types/string-editor'));
const NumberEditor = lazy(() => import('./types/number-editor'));
const BooleanEditor = lazy(() => import('./types/boolean-editor'));
const ObjectEditor = lazy(() => import('./types/object-editor'));
const ArrayEditor = lazy(() => import('./types/array-editor'));
```

**Interfaces** (1): TypeEditorProps

**Type Definitions** (1): editors

**React Components** (1): TypeEditor

**Functions/Constants** (7): StringEditor, NumberEditor, BooleanEditor, ObjectEditor, ArrayEditor, TypeEditor, type


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (1): react
**Relative Imports** (2): ../../types/json-schema, ../../types/validation

**Related Files in `web/src/components/jsonjoy-builder/components/schema-editor/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_type-editor.tsx`, `type-editor_test.tsx`