# File Documentation: dynamic-fom-header.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/components/dynamic-fom-header.tsx`
- **Type**: TypeScript React Component
- **Size**: 607 bytes (0.59 KB)
- **Lines**: 26
- **Words**: 60
- **Characters**: 607
- **Last Modified**: 2025-11-19T02:13:24.600586
- **Extension**: `.tsx`

## Original Source

```tsx
import { Button } from '@/components/ui/button';
import { FormLabel } from '@/components/ui/form';
import { Plus } from 'lucide-react';
import { ReactNode } from 'react';

export type FormListHeaderProps = {
  label: ReactNode;
  tooltip?: string;
  onClick?: () => void;
};

export function DynamicFormHeader({
  label,
  tooltip,
  onClick,
}: FormListHeaderProps) {
  return (
    <div className="flex items-center justify-between">
      <FormLabel tooltip={tooltip}>{label}</FormLabel>
      <Button variant={'ghost'} type="button" onClick={onClick}>
        <Plus />
      </Button>
    </div>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/components/dynamic-fom-header.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): type, DynamicFormHeader
**Imports** (4): @/components/ui/button, @/components/ui/form, lucide-react, react

## Detailed Component Breakdown

### Component/Function: `DynamicFormHeader`


## Dependencies & Imports

- `@/components/ui/button`
- `@/components/ui/form`
- `lucide-react`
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

- Potential test files: `web/src/pages/agent/form/components/dynamic-fom-header.tsx`, `web/src/pages/agent/form/components/dynamic-fom-header.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [dynamic-fom-header.tsx_kw.md](./dynamic-fom-header.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.010836*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
