# File Documentation: use-show-structured-output-dialog.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/agent-form/use-show-structured-output-dialog.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,028 bytes (1.00 KB)
- **Lines**: 33
- **Words**: 68
- **Characters**: 1,028
- **Last Modified**: 2025-11-19T02:13:24.589586
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/agent-form/use-show-structured-output-dialog.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useShowStructuredOutputDialog
**Imports** (5): @/components/jsonjoy-builder, @/constants/agent, @/hooks/common-hooks, react, react-hook-form

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/components/jsonjoy-builder`
- `@/constants/agent`
- `@/hooks/common-hooks`
- `react-hook-form`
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

- Potential test files: `web/src/pages/agent/form/agent-form/use-show-structured-output-dialog.ts`, `web/src/pages/agent/form/agent-form/use-show-structured-output-dialog.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [use-show-structured-output-dialog.ts_kw.md](./use-show-structured-output-dialog.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.911145*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
