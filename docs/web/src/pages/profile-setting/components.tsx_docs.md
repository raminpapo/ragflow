# Documentation: components.tsx

**Path**: `web/src/pages/profile-setting/components.tsx`  
**Lines**: 25  
**Size**: 699 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (2 total):
```typescript
import { Card, CardContent, CardHeader } from '@/components/ui/card';
import { PropsWithChildren } from 'react';
```

**Type Definitions** (1): ProfileSettingWrapperCardProps

**Functions/Constants** (2): Title, ProfileSettingWrapperCard


## Detailed Component Walkthrough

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

**Related Files in `web/src/pages/profile-setting/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_components.tsx`, `components_test.tsx`