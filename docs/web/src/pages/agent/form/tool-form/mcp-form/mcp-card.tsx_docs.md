# Documentation: mcp-card.tsx

**Path**: `web/src/pages/agent/form/tool-form/mcp-form/mcp-card.tsx`  
**Lines**: 21  
**Size**: 562 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Card, CardContent } from '@/components/ui/card';
import { IMCPTool } from '@/interfaces/database/mcp';
import { PropsWithChildren } from 'react';

export function MCPCard({
  data,
  children,
}: { data: IMCPTool } & PropsWithChildren) {
  return (
    <Card className="p-3">
      <CardContent className="p-0 flex gap-3">
        {children}
        <section>
          <div className="pb-3 text-sm">{data.name}</div>
          <p className="text-text-secondary text-xs">{data.description}</p>
        </section>
      </CardContent>
    </Card>
  );
}

```

## Overview

**Imports** (3 total):
```typescript
import { Card, CardContent } from '@/components/ui/card';
import { IMCPTool } from '@/interfaces/database/mcp';
import { PropsWithChildren } from 'react';
```

**Functions/Constants** (1): MCPCard


## Detailed Component Walkthrough

### `MCPCard`
**Type**: Function/Component
**Parameters**: `{
  data,
  children,
}: { data: IMCPTool } & PropsWithChildren`


## Dependencies and Relationships

**External Dependencies** (3): @/components/ui/card, @/interfaces/database/mcp, react

**Related Files in `web/src/pages/agent/form/tool-form/mcp-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_mcp-card.tsx`, `mcp-card_test.tsx`