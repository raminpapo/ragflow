# Documentation: chunk-toolbar.tsx

**Path**: `web/src/pages/chunk/chunk-toolbar.tsx`  
**Lines**: 25  
**Size**: 608 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (2 total):
```typescript
import { Button } from '@/components/ui/button';
import { Copy } from 'lucide-react';
```

**Interfaces** (1): ChunkToolbarProps

**Functions/Constants** (1): ChunkToolbar


## Detailed Component Walkthrough

### `ChunkToolbar`
**Type**: Function/Component
**Parameters**: `{ text }: ChunkToolbarProps`


## Dependencies and Relationships

**External Dependencies** (2): @/components/ui/button, lucide-react

**Related Files in `web/src/pages/chunk/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_chunk-toolbar.tsx`, `chunk-toolbar_test.tsx`