# Documentation: use-watch-change.ts

**Path**: `web/src/pages/agent/form/agent-form/use-watch-change.ts`  
**Lines**: 38  
**Size**: 1242 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { omit } from 'lodash';
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import { AgentStructuredOutputField, PromptRole } from '../../constant';
import useGraphStore from '../../store';

export function useWatchFormChange(id?: string, form?: UseFormReturn<any>) {
  let values = useWatch({ control: form?.control });
  const updateNodeForm = useGraphStore((state) => state.updateNodeForm);

  useEffect(() => {
    // Manually triggered form updates are synchronized to the canvas
    if (id && form?.formState.isDirty) {
      values = form?.getValues();
      let nextValues: any = {
        ...values,
        prompts: [{ role: PromptRole.User, content: values.prompts }],
      };

      if (values.showStructuredOutput) {
        nextValues = {
          ...nextValues,
          outputs: {
            ...values.outputs,
            [AgentStructuredOutputField]: values[AgentStructuredOutputField],
          },
        };
      } else {
        nextValues = {
          ...nextValues,
          outputs: omit(values.outputs, [AgentStructuredOutputField]),
        };
      }
      updateNodeForm(id, nextValues);
    }
  }, [form?.formState.isDirty, id, updateNodeForm, values]);
}

```

## Overview

**Imports** (5 total):
```typescript
import { omit } from 'lodash';
import { useEffect } from 'react';
import { UseFormReturn, useWatch } from 'react-hook-form';
import { AgentStructuredOutputField, PromptRole } from '../../constant';
import useGraphStore from '../../store';
```

**Functions/Constants** (2): useWatchFormChange, updateNodeForm


## Detailed Component Walkthrough

### `useWatchFormChange`
**Type**: Function/Component
**Parameters**: `id?: string, form?: UseFormReturn<any>`


## Dependencies and Relationships

**External Dependencies** (3): lodash, react, react-hook-form
**Relative Imports** (2): ../../constant, ../../store

**Related Files in `web/src/pages/agent/form/agent-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-watch-change.ts`, `use-watch-change_test.ts`