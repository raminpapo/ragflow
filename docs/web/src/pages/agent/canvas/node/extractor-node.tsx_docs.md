# Documentation: extractor-node.tsx

**Path**: `web/src/pages/agent/canvas/node/extractor-node.tsx`  
**Lines**: 16  
**Size**: 425 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (5 total):
```typescript
import { IRagNode } from '@/interfaces/database/agent';
import { NodeProps } from '@xyflow/react';
import { get } from 'lodash';
import { LLMLabelCard } from './card';
import { RagNode } from './index';
```

**Functions/Constants** (1): ExtractorNode


## Detailed Component Walkthrough

### `ExtractorNode`
**Type**: Function/Component
**Parameters**: `{ ...props }: NodeProps<IRagNode>`


## Dependencies and Relationships

**External Dependencies** (3): @/interfaces/database/agent, @xyflow/react, lodash
**Relative Imports** (2): ./card, ./index

**Related Files in `web/src/pages/agent/canvas/node/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_extractor-node.tsx`, `extractor-node_test.tsx`