# File Documentation: mcp-card.tsx

## File Metadata
- **Path**: `web/src/pages/profile-setting/mcp/mcp-card.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,371 bytes (2.32 KB)
- **Lines**: 75
- **Words**: 213
- **Characters**: 2,371
- **Last Modified**: 2025-11-19T02:13:24.800588
- **Extension**: `.tsx`

## Original Source

```tsx
import { Card, CardContent } from '@/components/ui/card';
import { Checkbox } from '@/components/ui/checkbox';
import { IMcpServer } from '@/interfaces/database/mcp';
import { formatDate } from '@/utils/date';
import { isPlainObject } from 'lodash';
import { useMemo } from 'react';
import { useTranslation } from 'react-i18next';
import { McpOperation } from './mcp-operation';
import { UseBulkOperateMCPReturnType } from './use-bulk-operate-mcp';
import { UseEditMcpReturnType } from './use-edit-mcp';

export type DatasetCardProps = {
  data: IMcpServer;
  isSelectionMode: boolean;
} & Pick<UseBulkOperateMCPReturnType, 'handleSelectChange' | 'selectedList'> &
  Pick<UseEditMcpReturnType, 'showEditModal'>;

export function McpCard({
  data,
  selectedList,
  handleSelectChange,
  showEditModal,
  isSelectionMode,
}: DatasetCardProps) {
  const { t } = useTranslation();
  const toolLength = useMemo(() => {
    const tools = data.variables?.tools;
    if (isPlainObject(tools)) {
      return Object.keys(tools || {}).length;
    }
    return 0;
  }, [data.variables?.tools]);
  const onCheckedChange = (checked: boolean) => {
    if (typeof checked === 'boolean') {
      handleSelectChange(data.id, checked);
    }
  };

  return (
    <Card key={data.id}>
      <CardContent className="p-2.5 pt-2 group">
        <section className="flex justify-between pb-2">
          <h3 className="text-base font-normal truncate flex-1 text-text-primary">
            {data.name}
          </h3>
          <div className="space-x-4">
            {isSelectionMode ? (
              <Checkbox
                checked={selectedList.includes(data.id)}
                onCheckedChange={onCheckedChange}
                onClick={(e) => {
                  e.stopPropagation();
                }}
              />
            ) : (
              <McpOperation
                mcpId={data.id}
                showEditModal={showEditModal}
              ></McpOperation>
            )}
          </div>
        </section>
        <div className="flex justify-between items-end text-xs text-text-secondary">
          <div className="w-full">
            <div className="line-clamp-1 pb-1">
              {toolLength} {t('mcp.cachedTools')}
            </div>
            <p>{formatDate(data.update_date)}</p>
          </div>
        </div>
      </CardContent>
    </Card>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/profile-setting/mcp/mcp-card.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): type, McpCard
**Imports** (10): @/components/ui/card, @/components/ui/checkbox, @/interfaces/database/mcp, @/utils/date, lodash, react, react-i18next, ./mcp-operation, ./use-bulk-operate-mcp, ./use-edit-mcp

## Detailed Component Breakdown

### Component/Function: `McpCard`


## Dependencies & Imports

- `./mcp-operation`
- `./use-bulk-operate-mcp`
- `./use-edit-mcp`
- `@/components/ui/card`
- `@/components/ui/checkbox`
- `@/interfaces/database/mcp`
- `@/utils/date`
- `lodash`
- `react-i18next`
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

- Potential test files: `web/src/pages/profile-setting/mcp/mcp-card.tsx`, `web/src/pages/profile-setting/mcp/mcp-card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [mcp-card.tsx_kw.md](./mcp-card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.979285*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
