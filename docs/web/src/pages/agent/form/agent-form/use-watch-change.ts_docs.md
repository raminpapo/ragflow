# File Documentation: use-watch-change.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/agent-form/use-watch-change.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,242 bytes (1.21 KB)
- **Lines**: 38
- **Words**: 101
- **Characters**: 1,242
- **Last Modified**: 2025-11-19T02:13:24.590586
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/agent-form/use-watch-change.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useWatchFormChange
**Imports** (5): lodash, react, react-hook-form, ../../constant, ../../store

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../constant`
- `../../store`
- `lodash`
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

- Potential test files: `web/src/pages/agent/form/agent-form/use-watch-change.ts`, `web/src/pages/agent/form/agent-form/use-watch-change.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [use-watch-change.ts_kw.md](./use-watch-change.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.917889*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
