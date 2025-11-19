# File Documentation: embed-container.tsx

## File Metadata
- **Path**: `web/src/components/embed-container.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,509 bytes (1.47 KB)
- **Lines**: 49
- **Words**: 158
- **Characters**: 1,509
- **Last Modified**: 2025-11-19T02:13:24.403584
- **Extension**: `.tsx`

## Original Source

```tsx
import { useFetchAppConf } from '@/hooks/logic-hooks';
import { RefreshCcw } from 'lucide-react';
import { PropsWithChildren } from 'react';
import { RAGFlowAvatar } from './ragflow-avatar';
import { Button } from './ui/button';

type EmbedContainerProps = {
  title: string;
  avatar?: string;
  handleReset?(): void;
} & PropsWithChildren;

export function EmbedContainer({
  title,
  avatar,
  children,
  handleReset,
}: EmbedContainerProps) {
  const appConf = useFetchAppConf();

  return (
    <section className="h-[100vh] flex justify-center items-center">
      <div className="w-40 flex gap-2 absolute left-3 top-12 items-center">
        <img src="/logo.svg" alt="" />
        <span className="text-2xl font-bold">{appConf.appName}</span>
      </div>
      <div className=" w-[80vw] border rounded-lg">
        <div className="flex justify-between items-center border-b p-3">
          <div className="flex gap-2 items-center">
            <RAGFlowAvatar avatar={avatar} name={title} isPerson />
            <div className="text-xl text-foreground">{title}</div>
          </div>
          <Button
            variant={'secondary'}
            className="text-sm text-foreground cursor-pointer"
            onClick={handleReset}
          >
            <div className="flex gap-1 items-center">
              <RefreshCcw size={14} />
              <span className="text-lg ">Reset</span>
            </div>
          </Button>
        </div>
        {children}
      </div>
    </section>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/embed-container.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): EmbedContainer
**Imports** (5): @/hooks/logic-hooks, lucide-react, react, ./ragflow-avatar, ./ui/button

## Detailed Component Breakdown

### Component/Function: `EmbedContainer`


## Dependencies & Imports

- `./ragflow-avatar`
- `./ui/button`
- `@/hooks/logic-hooks`
- `lucide-react`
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

- Potential test files: `web/src/components/embed-container.tsx`, `web/src/components/embed-container.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [embed-container.tsx_kw.md](./embed-container.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.995488*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
