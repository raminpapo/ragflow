# Documentation: tool-card.tsx

**Path**: `web/src/pages/profile-setting/mcp/tool-card.tsx`  
**Lines**: 17  
**Size**: 423 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (1 total):
```typescript
import { IMCPTool } from '@/interfaces/database/mcp';
```

**Type Definitions** (1): McpToolCardProps

**Functions/Constants** (1): McpToolCard


## Detailed Component Walkthrough

### `McpToolCard`
**Type**: Function/Component
**Parameters**: `{ data }: McpToolCardProps`


## Dependencies and Relationships

**External Dependencies** (1): @/interfaces/database/mcp

**Related Files in `web/src/pages/profile-setting/mcp/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_tool-card.tsx`, `tool-card_test.tsx`