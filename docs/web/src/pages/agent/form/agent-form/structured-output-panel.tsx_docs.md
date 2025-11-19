# Documentation: structured-output-panel.tsx

**Path**: `web/src/pages/agent/form/agent-form/structured-output-panel.tsx`  
**Lines**: 14  
**Size**: 346 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { JSONSchema, JsonSchemaVisualizer } from '@/components/jsonjoy-builder';

export function StructuredOutputPanel({ value }: { value: JSONSchema }) {
  return (
    <section className="h-48">
      <JsonSchemaVisualizer
        schema={value}
        readOnly
        showHeader={false}
      ></JsonSchemaVisualizer>
    </section>
  );
}

```

## Overview

**Imports** (1 total):
```typescript
import { JSONSchema, JsonSchemaVisualizer } from '@/components/jsonjoy-builder';
```

**Functions/Constants** (1): StructuredOutputPanel


## Detailed Component Walkthrough

### `StructuredOutputPanel`
**Type**: Function/Component
**Parameters**: `{ value }: { value: JSONSchema }`


## Dependencies and Relationships

**External Dependencies** (1): @/components/jsonjoy-builder

**Related Files in `web/src/pages/agent/form/agent-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_structured-output-panel.tsx`, `structured-output-panel_test.tsx`