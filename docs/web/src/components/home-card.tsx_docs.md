# File Documentation: home-card.tsx

## File Metadata
- **Path**: `web/src/components/home-card.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,910 bytes (1.87 KB)
- **Lines**: 67
- **Words**: 192
- **Characters**: 1,910
- **Last Modified**: 2025-11-19T02:13:24.412584
- **Extension**: `.tsx`

## Original Source

```tsx
import { RAGFlowAvatar } from '@/components/ragflow-avatar';
import { Card, CardContent } from '@/components/ui/card';
import { formatDate } from '@/utils/date';
import { ReactNode } from 'react';

interface IProps {
  data: {
    name: string;
    description?: string;
    avatar?: string;
    update_time?: string | number;
  };
  onClick?: () => void;
  moreDropdown: React.ReactNode;
  sharedBadge?: ReactNode;
  icon?: React.ReactNode;
}
export function HomeCard({
  data,
  onClick,
  moreDropdown,
  sharedBadge,
  icon,
}: IProps) {
  return (
    <Card
      onClick={() => {
        // navigateToSearch(data?.id);
        onClick?.();
      }}
    >
      <CardContent className="p-4 flex gap-2 items-start group h-full w-full hover:shadow-md">
        <div className="flex justify-between mb-4">
          <RAGFlowAvatar
            className="w-[32px] h-[32px]"
            avatar={data.avatar}
            name={data.name}
          />
        </div>
        <div className="flex flex-col justify-between gap-1 flex-1 h-full w-[calc(100%-50px)]">
          <section className="flex justify-between">
            <section className="flex flex-1 min-w-0 gap-1 items-center">
              <div className="text-base font-bold leading-snug truncate">
                {data.name}
              </div>
              {icon}
            </section>
            {moreDropdown}
          </section>

          <section className="flex flex-col gap-1 mt-1">
            <div className="whitespace-nowrap overflow-hidden text-ellipsis">
              {data.description}
            </div>
            <div className="flex justify-between items-center">
              <p className="text-sm opacity-80 whitespace-nowrap">
                {formatDate(data.update_time)}
              </p>
              {sharedBadge}
            </div>
          </section>
        </div>
      </CardContent>
    </Card>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/home-card.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): HomeCard
**Imports** (4): @/components/ragflow-avatar, @/components/ui/card, @/utils/date, react

## Detailed Component Breakdown

### Component/Function: `HomeCard`


## Dependencies & Imports

- `@/components/ragflow-avatar`
- `@/components/ui/card`
- `@/utils/date`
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

- Potential test files: `web/src/components/home-card.tsx`, `web/src/components/home-card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [home-card.tsx_kw.md](./home-card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.064550*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
