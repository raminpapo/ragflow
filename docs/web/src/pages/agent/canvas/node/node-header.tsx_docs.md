# File Documentation: node-header.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/node-header.tsx`
- **Type**: TypeScript React Component
- **Size**: 821 bytes (0.80 KB)
- **Lines**: 37
- **Words**: 85
- **Characters**: 821
- **Last Modified**: 2025-11-19T02:13:24.571586
- **Extension**: `.tsx`

## Original Source

```tsx
import { cn } from '@/lib/utils';
import { memo } from 'react';
import { Operator } from '../../constant';
import OperatorIcon from '../../operator-icon';
interface IProps {
  id: string;
  label: string;
  name: string;
  gap?: number;
  className?: string;
  wrapperClassName?: string;
  icon?: React.ReactNode;
}

const InnerNodeHeader = ({
  label,
  name,
  className,
  wrapperClassName,
  icon,
}: IProps) => {
  return (
    <section className={cn(wrapperClassName, 'pb-2')}>
      <div className={cn(className, 'flex gap-2.5')}>
        {icon || <OperatorIcon name={label as Operator}></OperatorIcon>}
        <span className="truncate text-center font-semibold text-sm">
          {name}
        </span>
      </div>
    </section>
  );
};

const NodeHeader = memo(InnerNodeHeader);

export default NodeHeader;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/node-header.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): NodeHeader
**Imports** (4): @/lib/utils, react, ../../constant, ../../operator-icon

## Detailed Component Breakdown

### Component/Function: `InnerNodeHeader`

### Component/Function: `NodeHeader`


## Dependencies & Imports

- `../../constant`
- `../../operator-icon`
- `@/lib/utils`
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

- Potential test files: `web/src/pages/agent/canvas/node/node-header.tsx`, `web/src/pages/agent/canvas/node/node-header.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [node-header.tsx_kw.md](./node-header.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.717203*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
