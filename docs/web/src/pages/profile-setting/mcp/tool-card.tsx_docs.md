# File Documentation: tool-card.tsx

## File Metadata
- **Path**: `web/src/pages/profile-setting/mcp/tool-card.tsx`
- **Type**: TypeScript React Component
- **Size**: 423 bytes (0.41 KB)
- **Lines**: 17
- **Words**: 50
- **Characters**: 423
- **Last Modified**: 2025-11-19T02:13:24.800588
- **Extension**: `.tsx`

## Original Source

```tsx
import { IMCPTool } from '@/interfaces/database/mcp';

export type McpToolCardProps = {
  data: IMCPTool;
};

export function McpToolCard({ data }: McpToolCardProps) {
  return (
    <section className="group py-2.5">
      <h3 className="text-sm font-semibold line-clamp-1 pb-2">{data.name}</h3>
      <div className="text-xs font-normal text-text-secondary">
        {data.description}
      </div>
    </section>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/profile-setting/mcp/tool-card.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): type, McpToolCard
**Imports** (1): @/interfaces/database/mcp

## Detailed Component Breakdown

### Component/Function: `McpToolCard`


## Dependencies & Imports

- `@/interfaces/database/mcp`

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

- Potential test files: `web/src/pages/profile-setting/mcp/tool-card.tsx`, `web/src/pages/profile-setting/mcp/tool-card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [tool-card.tsx_kw.md](./tool-card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.985435*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
