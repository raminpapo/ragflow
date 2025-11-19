# File Documentation: chunk-toolbar.tsx

## File Metadata
- **Path**: `web/src/pages/chunk/chunk-toolbar.tsx`
- **Type**: TypeScript React Component
- **Size**: 608 bytes (0.59 KB)
- **Lines**: 25
- **Words**: 64
- **Characters**: 608
- **Last Modified**: 2025-11-19T02:13:24.694587
- **Extension**: `.tsx`

## Original Source

```tsx
import { Button } from '@/components/ui/button';
import { Copy } from 'lucide-react';

interface ChunkToolbarProps {
  text: string;
}

export function ChunkToolbar({ text }: ChunkToolbarProps) {
  return (
    <div className="flex justify-between px-9">
      <span className="text-colors-text-neutral-strong text-3xl font-bold">
        {text}
      </span>
      <div className="flex items-center gap-3">
        <Button variant={'icon'} size={'icon'}>
          <Copy />
        </Button>
        <Button variant={'outline'} size={'sm'}>
          Export
        </Button>
      </div>
    </div>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/chunk/chunk-toolbar.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ChunkToolbar
**Imports** (2): @/components/ui/button, lucide-react

## Detailed Component Breakdown

### Component/Function: `ChunkToolbar`


## Dependencies & Imports

- `@/components/ui/button`
- `lucide-react`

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

- Potential test files: `web/src/pages/chunk/chunk-toolbar.tsx`, `web/src/pages/chunk/chunk-toolbar.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [chunk-toolbar.tsx_kw.md](./chunk-toolbar.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.939804*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
