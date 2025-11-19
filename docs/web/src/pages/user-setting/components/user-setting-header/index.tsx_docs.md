# Documentation: index.tsx

**Path**: `web/src/pages/user-setting/components/user-setting-header/index.tsx`  
**Lines**: 45  
**Size**: 1243 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (2 total):
```typescript
import { Card, CardContent, CardHeader } from '@/components/ui/card';
import { PropsWithChildren } from 'react';
```

**Type Definitions** (1): ProfileSettingWrapperCardProps

**Functions/Constants** (3): UserSettingHeader, Title, ProfileSettingWrapperCard


## Detailed Component Walkthrough

### `UserSettingHeader`
**Type**: Function/Component
**Parameters**: `{
  name,
  description,
}: {
  name: string;
  description?: string;
}`

### `Title`
**Type**: Function/Component
**Parameters**: `{ children }: PropsWithChildren`

### `ProfileSettingWrapperCard`
**Type**: Function/Component
**Parameters**: `{
  header,
  children,
}: ProfileSettingWrapperCardProps`


## Dependencies and Relationships

**External Dependencies** (2): @/components/ui/card, react

**Related Files in `web/src/pages/user-setting/components/user-setting-header/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`