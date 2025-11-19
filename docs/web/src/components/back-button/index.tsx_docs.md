# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/components/back-button/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 862 bytes (0.84 KB)
- **Lines**: 43
- **Words**: 89
- **Characters**: 862
- **Last Modified**: 2025-11-19T02:13:24.395584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/back-button/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): BackButton
**Imports** (6): @/lib/utils, i18next, lucide-react, react, umi, ../ui/button

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../ui/button`
- `@/lib/utils`
- `i18next`
- `lucide-react`
- `react`
- `umi`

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

- Potential test files: `web/src/components/back-button/index.tsx`, `web/src/components/back-button/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.919399*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
