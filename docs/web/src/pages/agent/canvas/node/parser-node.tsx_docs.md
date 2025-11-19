# File Documentation: parser-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/parser-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,779 bytes (1.74 KB)
- **Lines**: 58
- **Words**: 161
- **Characters**: 1,779
- **Last Modified**: 2025-11-19T02:13:24.573586
- **Extension**: `.tsx`

## Original Source

```tsx
import { NodeCollapsible } from '@/components/collapse';
import { BaseNode } from '@/interfaces/database/agent';
import { NodeProps, Position } from '@xyflow/react';
import { memo } from 'react';
import { useTranslation } from 'react-i18next';
import { NodeHandleId } from '../../constant';
import { ParserFormSchemaType } from '../../form/parser-form';
import { LabelCard } from './card';
import { CommonHandle } from './handle';
import { LeftHandleStyle, RightHandleStyle } from './handle-icon';
import NodeHeader from './node-header';
import { NodeWrapper } from './node-wrapper';

function ParserNode({
  id,
  data,
  isConnectable = true,
  selected,
}: NodeProps<BaseNode<ParserFormSchemaType>>) {
  const { t } = useTranslation();
  return (
    <NodeWrapper selected={selected}>
      <CommonHandle
        id={NodeHandleId.End}
        type="target"
        position={Position.Left}
        isConnectable={isConnectable}
        style={LeftHandleStyle}
        nodeId={id}
      ></CommonHandle>
      <CommonHandle
        type="source"
        position={Position.Right}
        isConnectable={isConnectable}
        id={NodeHandleId.Start}
        style={RightHandleStyle}
        nodeId={id}
        isConnectableEnd={false}
      ></CommonHandle>
      <NodeHeader id={id} name={data.name} label={data.label}></NodeHeader>

      <NodeCollapsible items={data.form?.setups}>
        {(x, idx) => (
          <LabelCard
            key={idx}
            className="flex flex-col text-text-primary gap-1"
          >
            <span className="text-text-secondary">Parser {idx + 1}</span>
            {t(`flow.fileFormatOptions.${x.fileFormat}`)}
          </LabelCard>
        )}
      </NodeCollapsible>
    </NodeWrapper>
  );
}

export default memo(ParserNode);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/parser-node.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): memo
**Imports** (12): @/components/collapse, @/interfaces/database/agent, @xyflow/react, react, react-i18next, ../../constant, ../../form/parser-form, ./card, ./handle, ./handle-icon, ./node-header, ./node-wrapper

## Detailed Component Breakdown

### Component/Function: `ParserNode`


## Dependencies & Imports

- `../../constant`
- `../../form/parser-form`
- `./card`
- `./handle-icon`
- `./handle`
- `./node-header`
- `./node-wrapper`
- `@/components/collapse`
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

- Potential test files: `web/src/pages/agent/canvas/node/parser-node.tsx`, `web/src/pages/agent/canvas/node/parser-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

13 keywords identified. See [parser-node.tsx_kw.md](./parser-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.731032*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
