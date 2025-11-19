# Documentation: use-build-prompt-options.ts

**Path**: `web/src/pages/agent/form/agent-form/use-build-prompt-options.ts`  
**Lines**: 45  
**Size**: 1148 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (5 total):
```typescript
import { useFetchPrompt } from '@/hooks/use-agent-request';
import { Edge } from '@xyflow/react';
import { useMemo } from 'react';
import { useTranslation } from 'react-i18next';
import { hasSubAgentOrTool } from '../../utils';
```

**Functions/Constants** (7): PromptIdentity, wrapPromptWithTag, capitalTag, useBuildPromptExtraPromptOptions, has, options, extraOptions


## Detailed Component Walkthrough

### `wrapPromptWithTag`
**Type**: Function/Component
**Parameters**: `text: string, tag: string`

### `useBuildPromptExtraPromptOptions`
**Type**: Function/Component
**Parameters**: `
  edges: Edge[],
  nodeId?: string,
`


## Dependencies and Relationships

**External Dependencies** (4): @/hooks/use-agent-request, @xyflow/react, react, react-i18next
**Relative Imports** (1): ../../utils

**Related Files in `web/src/pages/agent/form/agent-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-build-prompt-options.ts`, `use-build-prompt-options_test.ts`