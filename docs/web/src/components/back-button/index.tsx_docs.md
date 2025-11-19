# Documentation: index.tsx

**Path**: `web/src/components/back-button/index.tsx`  
**Lines**: 43  
**Size**: 862 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { cn } from '@/lib/utils';
import { t } from 'i18next';
import { ArrowBigLeft } from 'lucide-react';
import React from 'react';
import { useNavigate } from 'umi';
import { Button } from '../ui/button';

interface BackButtonProps
  extends React.ButtonHTMLAttributes<HTMLButtonElement> {
  to?: string;
}

const BackButton: React.FC<BackButtonProps> = ({
  to,
  className,
  children,
  ...props
}) => {
  const navigate = useNavigate();

  const handleClick = () => {
    if (to) {
      navigate(to);
    } else {
      navigate(-1);
    }
  };

  return (
    <Button
      variant="ghost"
      className={cn('gap-2 bg-bg-card border border-border-default', className)}
      onClick={handleClick}
      {...props}
    >
      <ArrowBigLeft className="h-4 w-4" />
      {children || t('common.back')}
    </Button>
  );
};

export default BackButton;

```

## Overview

**Imports** (6 total):
```typescript
import { cn } from '@/lib/utils';
import { t } from 'i18next';
import { ArrowBigLeft } from 'lucide-react';
import React from 'react';
import { useNavigate } from 'umi';
import { Button } from '../ui/button';
```

**Interfaces** (1): BackButtonProps

**React Components** (1): BackButton

**Functions/Constants** (3): BackButton, navigate, handleClick


## Detailed Component Walkthrough

### `handleClick`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (5): @/lib/utils, i18next, lucide-react, react, umi
**Relative Imports** (1): ../ui/button

**Related Files in `web/src/components/back-button/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`