# File Documentation: use-values.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/code-form/use-values.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,280 bytes (1.25 KB)
- **Lines**: 48
- **Words**: 125
- **Characters**: 1,280
- **Last Modified**: 2025-11-19T02:13:24.599586
- **Extension**: `.ts`

## Original Source

```typescript
import { ProgrammingLanguage } from '@/constants/agent';
import { ICodeForm } from '@/interfaces/database/agent';
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { isEmpty } from 'lodash';
import { useMemo } from 'react';
import { initialCodeValues } from '../../constant';

function convertToArray(args: Record<string, string>) {
  return Object.entries(args).map(([key, value]) => ({
    name: key,
    type: value,
  }));
}

type OutputsFormType = { name: string; type: string };

function convertOutputsToArray({ lang, outputs = {} }: ICodeForm) {
  if (lang === ProgrammingLanguage.Python) {
    return Object.entries(outputs).map(([key, val]) => ({
      name: key,
      type: val.type,
    }));
  }
  return Object.entries(outputs).reduce<OutputsFormType>((pre, [key, val]) => {
    pre.name = key;
    pre.type = val.type;
    return pre;
  }, {} as OutputsFormType);
}

export function useValues(node?: RAGFlowNodeType) {
  const values = useMemo(() => {
    const formData = node?.data?.form;

    if (isEmpty(formData)) {
      return initialCodeValues;
    }

    return {
      ...formData,
      arguments: convertToArray(formData.arguments),
      outputs: convertOutputsToArray(formData),
    };
  }, [node?.data?.form]);

  return values;
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/code-form/use-values.ts`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (1): useValues
**Imports** (6): @/constants/agent, @/interfaces/database/agent, @/interfaces/database/flow, lodash, react, ../../constant

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../constant`
- `@/constants/agent`
- `@/interfaces/database/agent`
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

- Potential test files: `web/src/pages/agent/form/code-form/use-values.ts`, `web/src/pages/agent/form/code-form/use-values.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [use-values.ts_kw.md](./use-values.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.997247*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
