# File Documentation: use-build-prompt-options.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/agent-form/use-build-prompt-options.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,148 bytes (1.12 KB)
- **Lines**: 45
- **Words**: 104
- **Characters**: 1,148
- **Last Modified**: 2025-11-19T02:13:24.589586
- **Extension**: `.ts`

## Original Source

```typescript
import { useFetchPrompt } from '@/hooks/use-agent-request';
import { Edge } from '@xyflow/react';
import { useMemo } from 'react';
import { useTranslation } from 'react-i18next';
import { hasSubAgentOrTool } from '../../utils';

export const PromptIdentity = 'RAGFlow-Prompt';

function wrapPromptWithTag(text: string, tag: string) {
  const capitalTag = tag.toUpperCase();
  return `<${capitalTag}>
  ${text}
</${capitalTag}>`;
}

export function useBuildPromptExtraPromptOptions(
  edges: Edge[],
  nodeId?: string,
) {
  const { data: prompts } = useFetchPrompt();
  const { t } = useTranslation();
  const has = hasSubAgentOrTool(edges, nodeId);

  const options = useMemo(() => {
    return Object.entries(prompts || {})
      .map(([key, value]) => ({
        label: key,
        value: wrapPromptWithTag(value, key),
        icon: null,
      }))
      .filter((x) => {
        if (!has) {
          return x.label === 'citation_guidelines';
        }
        return true;
      });
  }, [has, prompts]);

  const extraOptions = [
    { label: PromptIdentity, title: t('flow.frameworkPrompts'), options },
  ];

  return { extraOptions };
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form/agent-form/use-build-prompt-options.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): PromptIdentity, useBuildPromptExtraPromptOptions
**Imports** (5): @/hooks/use-agent-request, @xyflow/react, react, react-i18next, ../../utils

## Detailed Component Breakdown

### Component/Function: `PromptIdentity`


## Dependencies & Imports

- `../../utils`
- `@/hooks/use-agent-request`
- `@xyflow/react`
- `react-i18next`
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

- Potential test files: `web/src/pages/agent/form/agent-form/use-build-prompt-options.ts`, `web/src/pages/agent/form/agent-form/use-build-prompt-options.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [use-build-prompt-options.ts_kw.md](./use-build-prompt-options.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.904330*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
