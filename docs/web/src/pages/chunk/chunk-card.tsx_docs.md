# File Documentation: chunk-card.tsx

## File Metadata
- **Path**: `web/src/pages/chunk/chunk-card.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,380 bytes (1.35 KB)
- **Lines**: 46
- **Words**: 151
- **Characters**: 1,380
- **Last Modified**: 2025-11-19T02:13:24.694587
- **Extension**: `.tsx`

## Original Source

```tsx
import { Card, CardContent } from '@/components/ui/card';
import { Switch } from '@/components/ui/switch';
import { Annoyed } from 'lucide-react';

interface ParsedPageCardProps {
  page: string;
  content: string;
}

export function ParsedPageCard({ page, content }: ParsedPageCardProps) {
  return (
    <Card className="bg-colors-outline-neutral-standard border-colors-outline-neutral-strong rounded-3xl">
      <CardContent className="p-4">
        <p className="text-colors-text-neutral-standard text-base">{page}</p>
        <div className="text-colors-text-neutral-strong text-lg mt-2">
          {content}
        </div>
      </CardContent>
    </Card>
  );
}

interface ChunkCardProps {
  activated: boolean;
  content: string;
}

export function ChunkCard({ content }: ChunkCardProps) {
  return (
    <Card className="bg-colors-outline-neutral-standard border-colors-outline-neutral-strong rounded-3xl">
      <CardContent className="p-4">
        <div className="flex justify-between items-center">
          <Annoyed />
          <div className="flex items-center space-x-2">
            <Switch />
            <span className="text-colors-text-neutral-strong">Active</span>
          </div>
        </div>
        <div className="text-colors-text-neutral-strong text-lg mt-2 line-clamp-4">
          {content}
        </div>
      </CardContent>
    </Card>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/chunk/chunk-card.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): ParsedPageCard, ChunkCard
**Imports** (3): @/components/ui/card, @/components/ui/switch, lucide-react

## Detailed Component Breakdown

### Component/Function: `ParsedPageCard`

### Component/Function: `ChunkCard`


## Dependencies & Imports

- `@/components/ui/card`
- `@/components/ui/switch`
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

- Potential test files: `web/src/pages/chunk/chunk-card.tsx`, `web/src/pages/chunk/chunk-card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [chunk-card.tsx_kw.md](./chunk-card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.932482*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
