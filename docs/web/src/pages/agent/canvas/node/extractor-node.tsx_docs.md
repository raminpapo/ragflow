# File Documentation: extractor-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/extractor-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 425 bytes (0.42 KB)
- **Lines**: 16
- **Words**: 43
- **Characters**: 425
- **Last Modified**: 2025-11-19T02:13:24.568586
- **Extension**: `.tsx`

## Original Source

```tsx
import { IRagNode } from '@/interfaces/database/agent';
import { NodeProps } from '@xyflow/react';
import { get } from 'lodash';
import { LLMLabelCard } from './card';
import { RagNode } from './index';

export function ExtractorNode({ ...props }: NodeProps<IRagNode>) {
  const { data } = props;

  return (
    <RagNode {...props}>
      <LLMLabelCard llmId={get(data, 'form.llm_id')}></LLMLabelCard>
    </RagNode>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/extractor-node.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ExtractorNode
**Imports** (5): @/interfaces/database/agent, @xyflow/react, lodash, ./card, ./index

## Detailed Component Breakdown

### Component/Function: `ExtractorNode`


## Dependencies & Imports

- `./card`
- `./index`
- `@/interfaces/database/agent`
- `@xyflow/react`
- `lodash`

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

- Potential test files: `web/src/pages/agent/canvas/node/extractor-node.tsx`, `web/src/pages/agent/canvas/node/extractor-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [extractor-node.tsx_kw.md](./extractor-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.676292*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
