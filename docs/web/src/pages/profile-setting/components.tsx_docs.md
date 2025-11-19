# File Documentation: components.tsx

## File Metadata
- **Path**: `web/src/pages/profile-setting/components.tsx`
- **Type**: TypeScript React Component
- **Size**: 699 bytes (0.68 KB)
- **Lines**: 25
- **Words**: 67
- **Characters**: 699
- **Last Modified**: 2025-11-19T02:13:24.797588
- **Extension**: `.tsx`

## Original Source

```tsx
import { Card, CardContent, CardHeader } from '@/components/ui/card';
import { PropsWithChildren } from 'react';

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
    <Card className="w-full border-border-button bg-transparent relative">
      <CardHeader className="border-b border-border-button p-5">
        {header}
      </CardHeader>
      <CardContent className="p-5">{children}</CardContent>
    </Card>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/profile-setting/components.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): Title, ProfileSettingWrapperCard
**Imports** (2): @/components/ui/card, react

## Detailed Component Breakdown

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

- Potential test files: `web/src/pages/profile-setting/components.tsx`, `web/src/pages/profile-setting/components.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [components.tsx_kw.md](./components.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.952546*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
