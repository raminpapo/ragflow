# File Documentation: use-values.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/agent-form/use-values.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,058 bytes (1.03 KB)
- **Lines**: 40
- **Words**: 112
- **Characters**: 1,058
- **Last Modified**: 2025-11-19T02:13:24.590586
- **Extension**: `.ts`

## Original Source

```typescript
import { useFetchModelId } from '@/hooks/logic-hooks';
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { get, isEmpty, omit } from 'lodash';
import { useMemo } from 'react';
import { initialAgentValues } from '../../constant';

// You need to exclude the mcp and tools fields that are not in the form,
// otherwise the form data update will reset the tools or mcp data to an array
function omitToolsAndMcp(values: Record<string, any>) {
  return omit(values, ['mcp', 'tools']);
}

export function useValues(node?: RAGFlowNodeType) {
  const llmId = useFetchModelId();

  const defaultValues = useMemo(
    () => ({
      ...omitToolsAndMcp(initialAgentValues),
      llm_id: llmId,
      prompts: '',
    }),
    [llmId],
  );

  const values = useMemo(() => {
    const formData = node?.data?.form;

    if (isEmpty(formData)) {
      return defaultValues;
    }

    return {
      ...omitToolsAndMcp(formData),
      prompts: get(formData, 'prompts.0.content', ''),
    };
  }, [defaultValues, node?.data?.form]);

  return values;
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/agent-form/use-values.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): useValues
**Imports** (5): @/hooks/logic-hooks, @/interfaces/database/flow, lodash, react, ../../constant

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../constant`
- `@/hooks/logic-hooks`
- `@/interfaces/database/flow`
- `lodash`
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

- Potential test files: `web/src/pages/agent/form/agent-form/use-values.ts`, `web/src/pages/agent/form/agent-form/use-values.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [use-values.ts_kw.md](./use-values.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.914769*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
