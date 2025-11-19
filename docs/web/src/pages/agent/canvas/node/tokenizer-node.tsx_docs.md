# File Documentation: tokenizer-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/tokenizer-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,670 bytes (1.63 KB)
- **Lines**: 54
- **Words**: 160
- **Characters**: 1,670
- **Last Modified**: 2025-11-19T02:13:24.576586
- **Extension**: `.tsx`

## Original Source

```tsx
import { BaseNode } from '@/interfaces/database/agent';
import { NodeProps, Position } from '@xyflow/react';
import { memo } from 'react';
import { useTranslation } from 'react-i18next';
import { NodeHandleId } from '../../constant';
import { TokenizerFormSchemaType } from '../../form/tokenizer-form';
import { LabelCard } from './card';
import { CommonHandle } from './handle';
import { LeftHandleStyle } from './handle-icon';
import NodeHeader from './node-header';
import { NodeWrapper } from './node-wrapper';
import { ToolBar } from './toolbar';

function TokenizerNode({
  id,
  data,
  isConnectable = true,
  selected,
}: NodeProps<BaseNode<TokenizerFormSchemaType>>) {
  const { t } = useTranslation();

  return (
    <ToolBar
      selected={selected}
      id={id}
      label={data.label}
      showRun={false}
      showCopy={false}
    >
      <NodeWrapper selected={selected}>
        <CommonHandle
          id={NodeHandleId.End}
          type="target"
          position={Position.Left}
          isConnectable={isConnectable}
          style={LeftHandleStyle}
          nodeId={id}
        ></CommonHandle>
        <NodeHeader id={id} name={data.name} label={data.label}></NodeHeader>
        <LabelCard className="text-text-primary flex justify-between flex-col gap-1">
          <span className="text-text-secondary">{t('flow.searchMethod')}</span>
          <ul className="space-y-1">
            {data.form?.search_method.map((x) => (
              <li key={x}>{t(`flow.tokenizerSearchMethodOptions.${x}`)}</li>
            ))}
          </ul>
        </LabelCard>
      </NodeWrapper>
    </ToolBar>
  );
}

export default memo(TokenizerNode);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/tokenizer-node.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): memo
**Imports** (12): @/interfaces/database/agent, @xyflow/react, react, react-i18next, ../../constant, ../../form/tokenizer-form, ./card, ./handle, ./handle-icon, ./node-header, ./node-wrapper, ./toolbar

## Detailed Component Breakdown

### Component/Function: `TokenizerNode`


## Dependencies & Imports

- `../../constant`
- `../../form/tokenizer-form`
- `./card`
- `./handle-icon`
- `./handle`
- `./node-header`
- `./node-wrapper`
- `./toolbar`
- `@/interfaces/database/agent`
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

- Potential test files: `web/src/pages/agent/canvas/node/tokenizer-node.tsx`, `web/src/pages/agent/canvas/node/tokenizer-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [tokenizer-node.tsx_kw.md](./tokenizer-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.770946*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
