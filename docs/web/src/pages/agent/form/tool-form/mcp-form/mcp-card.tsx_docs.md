# File Documentation: mcp-card.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/tool-form/mcp-form/mcp-card.tsx`
- **Type**: TypeScript React Component
- **Size**: 562 bytes (0.55 KB)
- **Lines**: 21
- **Words**: 61
- **Characters**: 562
- **Last Modified**: 2025-11-19T02:13:24.644587
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/tool-form/mcp-form/mcp-card.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): MCPCard
**Imports** (3): @/components/ui/card, @/interfaces/database/mcp, react

## Detailed Component Breakdown

### Component/Function: `MCPCard`


## Dependencies & Imports

- `@/components/ui/card`
- `@/interfaces/database/mcp`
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

- Potential test files: `web/src/pages/agent/form/tool-form/mcp-form/mcp-card.tsx`, `web/src/pages/agent/form/tool-form/mcp-form/mcp-card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [mcp-card.tsx_kw.md](./mcp-card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.366788*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
