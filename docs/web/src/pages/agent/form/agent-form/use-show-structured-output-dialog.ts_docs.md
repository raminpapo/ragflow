# Documentation: use-show-structured-output-dialog.ts

**Path**: `web/src/pages/agent/form/agent-form/use-show-structured-output-dialog.ts`  
**Lines**: 33  
**Size**: 1028 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { JSONSchema } from '@/components/jsonjoy-builder';
import { AgentStructuredOutputField } from '@/constants/agent';
import { useSetModalState } from '@/hooks/common-hooks';
import { useCallback } from 'react';
import { UseFormReturn } from 'react-hook-form';

export function useShowStructuredOutputDialog(form: UseFormReturn<any>) {
  const {
    visible: structuredOutputDialogVisible,
    showModal: showStructuredOutputDialog,
    hideModal: hideStructuredOutputDialog,
  } = useSetModalState();

  const initialStructuredOutput = form.getValues(AgentStructuredOutputField);

  const handleStructuredOutputDialogOk = useCallback(
    (values: JSONSchema) => {
      // Sync data to canvas
      form.setValue(AgentStructuredOutputField, values);
      hideStructuredOutputDialog();
    },
    [form, hideStructuredOutputDialog],
  );

  return {
    initialStructuredOutput,
    structuredOutputDialogVisible,
    showStructuredOutputDialog,
    hideStructuredOutputDialog,
    handleStructuredOutputDialogOk,
  };
}

```

## Overview

**Imports** (5 total):
```typescript
import { JSONSchema } from '@/components/jsonjoy-builder';
import { AgentStructuredOutputField } from '@/constants/agent';
import { useSetModalState } from '@/hooks/common-hooks';
import { useCallback } from 'react';
import { UseFormReturn } from 'react-hook-form';
```

**Functions/Constants** (3): useShowStructuredOutputDialog, initialStructuredOutput, handleStructuredOutputDialogOk


## Detailed Component Walkthrough

### `useShowStructuredOutputDialog`
**Type**: Function/Component
**Parameters**: `form: UseFormReturn<any>`


## Dependencies and Relationships

**External Dependencies** (5): @/components/jsonjoy-builder, @/constants/agent, @/hooks/common-hooks, react, react-hook-form

**Related Files in `web/src/pages/agent/form/agent-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-show-structured-output-dialog.ts`, `use-show-structured-output-dialog_test.ts`