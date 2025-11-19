# Documentation: index.tsx

**Path**: `web/src/pages/agent/form/akshare-form/index.tsx`  
**Lines**: 23  
**Size**: 627 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { TopNFormField } from '@/components/top-n-item';
import { Form } from '@/components/ui/form';
import { INextOperatorForm } from '../../interface';
import { DynamicInputVariable } from '../components/next-dynamic-input-variable';

const AkShareForm = ({ form, node }: INextOperatorForm) => {
  return (
    <Form {...form}>
      <form
        className="space-y-6"
        onSubmit={(e) => {
          e.preventDefault();
        }}
      >
        <DynamicInputVariable node={node}></DynamicInputVariable>
        <TopNFormField max={99}></TopNFormField>
      </form>
    </Form>
  );
};

export default AkShareForm;

```

## Overview

**Imports** (4 total):
```typescript
import { TopNFormField } from '@/components/top-n-item';
import { Form } from '@/components/ui/form';
import { INextOperatorForm } from '../../interface';
import { DynamicInputVariable } from '../components/next-dynamic-input-variable';
```

**Functions/Constants** (1): AkShareForm


## Detailed Component Walkthrough

### `AkShareForm`
**Type**: Function/Component
**Parameters**: `{ form, node }: INextOperatorForm`


## Dependencies and Relationships

**External Dependencies** (2): @/components/top-n-item, @/components/ui/form
**Relative Imports** (2): ../../interface, ../components/next-dynamic-input-variable

**Related Files in `web/src/pages/agent/form/akshare-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`