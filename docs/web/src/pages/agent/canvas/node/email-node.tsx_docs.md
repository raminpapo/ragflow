# File Documentation: email-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/email-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,476 bytes (2.42 KB)
- **Lines**: 81
- **Words**: 216
- **Characters**: 2,472
- **Last Modified**: 2025-11-19T02:13:24.567586
- **Extension**: `.tsx`

## Original Source

```tsx
import { IEmailNode } from '@/interfaces/database/flow';
import { Handle, NodeProps, Position } from '@xyflow/react';
import { Flex } from 'antd';
import classNames from 'classnames';
import { memo, useState } from 'react';
import { LeftHandleStyle, RightHandleStyle } from './handle-icon';
import styles from './index.less';
import NodeHeader from './node-header';

export function InnerEmailNode({
  id,
  data,
  isConnectable = true,
  selected,
}: NodeProps<IEmailNode>) {
  const [showDetails, setShowDetails] = useState(false);

  return (
    <section
      className={classNames(styles.ragNode, {
        [styles.selectedNode]: selected,
      })}
    >
      <Handle
        id="c"
        type="source"
        position={Position.Left}
        isConnectable={isConnectable}
        className={styles.handle}
        style={LeftHandleStyle}
      ></Handle>
      <Handle
        type="source"
        position={Position.Right}
        isConnectable={isConnectable}
        className={styles.handle}
        style={RightHandleStyle}
        id="b"
      ></Handle>
      <NodeHeader id={id} name={data.name} label={data.label}></NodeHeader>

      <Flex vertical gap={8} className={styles.emailNodeContainer}>
        <div
          className={styles.emailConfig}
          onClick={() => setShowDetails(!showDetails)}
        >
          <div className={styles.configItem}>
            <span className={styles.configLabel}>SMTP:</span>
            <span className={styles.configValue}>{data.form?.smtp_server}</span>
          </div>
          <div className={styles.configItem}>
            <span className={styles.configLabel}>Port:</span>
            <span className={styles.configValue}>{data.form?.smtp_port}</span>
          </div>
          <div className={styles.configItem}>
            <span className={styles.configLabel}>From:</span>
            <span className={styles.configValue}>{data.form?.email}</span>
          </div>
          <div className={styles.expandIcon}>{showDetails ? '▼' : '▶'}</div>
        </div>

        {showDetails && (
          <div className={styles.jsonExample}>
            <div className={styles.jsonTitle}>Expected Input JSON:</div>
            <pre className={styles.jsonContent}>
              {`{
  "to_email": "...",
  "cc_email": "...", 
  "subject": "...",
  "content": "..."
}`}
            </pre>
          </div>
        )}
      </Flex>
    </section>
  );
}

export const EmailNode = memo(InnerEmailNode);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/email-node.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): InnerEmailNode, EmailNode
**Imports** (8): @/interfaces/database/flow, @xyflow/react, antd, classnames, react, ./handle-icon, ./index.less, ./node-header

## Detailed Component Breakdown

### Component/Function: `InnerEmailNode`

### Component/Function: `EmailNode`


## Dependencies & Imports

- `./handle-icon`
- `./index.less`
- `./node-header`
- `@/interfaces/database/flow`
- `@xyflow/react`
- `antd`
- `classnames`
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

- Potential test files: `web/src/pages/agent/canvas/node/email-node.tsx`, `web/src/pages/agent/canvas/node/email-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [email-node.tsx_kw.md](./email-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.673155*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
