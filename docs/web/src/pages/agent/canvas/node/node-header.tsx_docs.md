# Documentation: node-header.tsx

**Path**: `web/src/pages/agent/canvas/node/node-header.tsx`  
**Lines**: 37  
**Size**: 821 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (4 total):
```typescript
import { cn } from '@/lib/utils';
import { memo } from 'react';
import { Operator } from '../../constant';
import OperatorIcon from '../../operator-icon';
```

**Interfaces** (1): IProps

**Functions/Constants** (2): InnerNodeHeader, NodeHeader


## Detailed Component Walkthrough

### `InnerNodeHeader`
**Type**: Function/Component
**Parameters**: `{
  label,
  name,
  className,
  wrapperClassName,
  icon,
}: IProps`


## Dependencies and Relationships

**External Dependencies** (2): @/lib/utils, react
**Relative Imports** (2): ../../constant, ../../operator-icon

**Related Files in `web/src/pages/agent/canvas/node/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_node-header.tsx`, `node-header_test.tsx`