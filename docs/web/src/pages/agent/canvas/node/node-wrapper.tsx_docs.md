# File Documentation: node-wrapper.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/node-wrapper.tsx`
- **Type**: TypeScript React Component
- **Size**: 504 bytes (0.49 KB)
- **Lines**: 19
- **Words**: 54
- **Characters**: 504
- **Last Modified**: 2025-11-19T02:13:24.571586
- **Extension**: `.tsx`

## Original Source

```tsx
import { cn } from '@/lib/utils';
import { HTMLAttributes } from 'react';

type IProps = HTMLAttributes<HTMLDivElement> & { selected?: boolean };

export function NodeWrapper({ children, className, selected }: IProps) {
  return (
    <section
      className={cn(
        'bg-bg-component p-2.5 rounded-md w-[200px] border border-border-button text-xs group hover:shadow-md',
        { 'border border-accent-primary': selected },
        className,
      )}
    >
      {children}
    </section>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/node-wrapper.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): NodeWrapper
**Imports** (2): @/lib/utils, react

## Detailed Component Breakdown

### Component/Function: `NodeWrapper`


## Dependencies & Imports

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

- Potential test files: `web/src/pages/agent/canvas/node/node-wrapper.tsx`, `web/src/pages/agent/canvas/node/node-wrapper.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

1 keywords identified. See [node-wrapper.tsx_kw.md](./node-wrapper.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.720185*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
