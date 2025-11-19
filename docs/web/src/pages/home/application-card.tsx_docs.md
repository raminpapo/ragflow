# File Documentation: application-card.tsx

## File Metadata
- **Path**: `web/src/pages/home/application-card.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,653 bytes (1.61 KB)
- **Lines**: 58
- **Words**: 180
- **Characters**: 1,653
- **Last Modified**: 2025-11-19T02:13:24.771588
- **Extension**: `.tsx`

## Original Source

```tsx
import { RAGFlowAvatar } from '@/components/ragflow-avatar';
import { Card, CardContent } from '@/components/ui/card';
import { formatDate } from '@/utils/date';
import { ChevronRight } from 'lucide-react';

type ApplicationCardProps = {
  app: {
    avatar?: string;
    title: string;
    update_time: number;
  };
  onClick?(): void;
  moreDropdown: React.ReactNode;
};

export function ApplicationCard({
  app,
  onClick,
  moreDropdown,
}: ApplicationCardProps) {
  return (
    <Card className="w-[264px]" onClick={onClick}>
      <CardContent className="p-2.5  group flex justify-between w-full">
        <div className="flex items-center gap-2.5 w-full">
          <RAGFlowAvatar
            className="size-14 rounded-lg"
            avatar={app.avatar}
            name={app.title || 'CN'}
          ></RAGFlowAvatar>
          <div className="flex-1">
            <h3 className="text-sm font-normal line-clamp-1 mb-1 text-ellipsis w-[160px] overflow-hidden">
              {app.title}
            </h3>
            <p className="text-xs font-normal text-text-secondary">
              {formatDate(app.update_time)}
            </p>
          </div>
        </div>
        {moreDropdown}
      </CardContent>
    </Card>
  );
}

export type SeeAllAppCardProps = {
  click(): void;
};

export function SeeAllAppCard({ click }: SeeAllAppCardProps) {
  return (
    <Card className="w-full min-h-[76px] cursor-pointer" onClick={click}>
      <CardContent className="p-2.5 pt-1 w-full h-full flex items-center justify-center gap-1.5 text-text-secondary">
        See All <ChevronRight className="size-4" />
      </CardContent>
    </Card>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/home/application-card.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (3): ApplicationCard, type, SeeAllAppCard
**Imports** (4): @/components/ragflow-avatar, @/components/ui/card, @/utils/date, lucide-react

## Detailed Component Breakdown

### Component/Function: `ApplicationCard`

### Component/Function: `SeeAllAppCard`


## Dependencies & Imports

- `@/components/ragflow-avatar`
- `@/components/ui/card`
- `@/utils/date`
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

- Potential test files: `web/src/pages/home/application-card.tsx`, `web/src/pages/home/application-card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [application-card.tsx_kw.md](./application-card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.695583*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
