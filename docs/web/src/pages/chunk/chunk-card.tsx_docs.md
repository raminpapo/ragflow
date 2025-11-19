# Documentation: chunk-card.tsx

**Path**: `web/src/pages/chunk/chunk-card.tsx`  
**Lines**: 46  
**Size**: 1380 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (3 total):
```typescript
import { Card, CardContent } from '@/components/ui/card';
import { Switch } from '@/components/ui/switch';
import { Annoyed } from 'lucide-react';
```

**Interfaces** (2): ParsedPageCardProps, ChunkCardProps

**Functions/Constants** (2): ParsedPageCard, ChunkCard


## Detailed Component Walkthrough

### `ParsedPageCard`
**Type**: Function/Component
**Parameters**: `{ page, content }: ParsedPageCardProps`

### `ChunkCard`
**Type**: Function/Component
**Parameters**: `{ content }: ChunkCardProps`


## Dependencies and Relationships

**External Dependencies** (3): @/components/ui/card, @/components/ui/switch, lucide-react

**Related Files in `web/src/pages/chunk/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_chunk-card.tsx`, `chunk-card_test.tsx`