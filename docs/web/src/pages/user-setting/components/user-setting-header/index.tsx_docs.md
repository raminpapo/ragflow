# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/user-setting/components/user-setting-header/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,243 bytes (1.21 KB)
- **Lines**: 45
- **Words**: 128
- **Characters**: 1,243
- **Last Modified**: 2025-11-19T02:13:24.809588
- **Extension**: `.tsx`

## Original Source

```tsx
import { Card, CardContent, CardHeader } from '@/components/ui/card';
import { PropsWithChildren } from 'react';

export const UserSettingHeader = ({
  name,
  description,
}: {
  name: string;
  description?: string;
}) => {
  return (
    <>
      <header className="flex flex-col gap-1 justify-between items-start p-0">
        <div className="text-2xl font-medium text-text-primary">{name}</div>
        {description && (
          <div className="text-sm text-text-secondary ">{description}</div>
        )}
      </header>
      {/* <Separator className="border-border-button bg-border-button h-[0.5px]" /> */}
    </>
  );
};

export function Title({ children }: PropsWithChildren) {
  return <span className="font-bold text-xl">{children}</span>;
}

type ProfileSettingWrapperCardProps = {
  header: React.ReactNode;
} & PropsWithChildren;

export function ProfileSettingWrapperCard({
  header,
  children,
}: ProfileSettingWrapperCardProps) {
  return (
    <Card className="w-full border-border-button bg-transparent relative border-[0.5px]">
      <CardHeader className="border-b-[0.5px] border-border-button p-5 ">
        {header}
      </CardHeader>
      <CardContent className="p-5">{children}</CardContent>
    </Card>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/user-setting/components/user-setting-header/index.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (3): UserSettingHeader, Title, ProfileSettingWrapperCard
**Imports** (2): @/components/ui/card, react

## Detailed Component Breakdown

### Component/Function: `UserSettingHeader`

### Component/Function: `Title`

### Component/Function: `ProfileSettingWrapperCard`


## Dependencies & Imports

- `@/components/ui/card`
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

- Potential test files: `web/src/pages/user-setting/components/user-setting-header/index.tsx`, `web/src/pages/user-setting/components/user-setting-header/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.056994*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
