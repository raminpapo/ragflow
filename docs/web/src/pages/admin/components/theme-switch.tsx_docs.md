# File Documentation: theme-switch.tsx

## File Metadata
- **Path**: `web/src/pages/admin/components/theme-switch.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,140 bytes (2.09 KB)
- **Lines**: 62
- **Words**: 244
- **Characters**: 2,140
- **Last Modified**: 2025-11-19T02:13:24.553586
- **Extension**: `.tsx`

## Original Source

```tsx
import { useIsDarkTheme, useTheme } from '@/components/theme-provider';
import { ThemeEnum } from '@/constants/common';
import { cn } from '@/lib/utils';
import { Root, Thumb } from '@radix-ui/react-switch';
import { LucideMoon, LucideSun } from 'lucide-react';
import { forwardRef } from 'react';

const ThemeSwitch = forwardRef<
  React.ElementRef<typeof Root>,
  React.ComponentPropsWithoutRef<typeof Root>
>(({ className, ...props }, ref) => {
  const { setTheme } = useTheme();
  const isDark = useIsDarkTheme();

  return (
    <Root
      ref={ref}
      className={cn(
        'group/theme-switch relative rounded-full outline-none self-center focus-visible:ring-1 focus-visible:ring-accent-primary',
        className,
      )}
      {...props}
      checked={isDark}
      onCheckedChange={(value) =>
        setTheme(value ? ThemeEnum.Dark : ThemeEnum.Light)
      }
    >
      <div className="self-center p-3 py-2 rounded-full bg-bg-card transition-[background-color] duration-300">
        <div className="h-full flex items-center justify-between gap-4 relative z-[1] text-text-disabled transition-[text-color] duration-300 delay-75">
          <LucideSun
            className={cn('size-[1em]', !isDark && 'text-text-primary')}
          />
          <LucideMoon
            className={cn('size-[1em]', isDark && 'text-text-primary')}
          />
        </div>
      </div>

      <Thumb
        className={cn(
          'absolute top-0 left-0 w-[calc(50%+.25rem)] p-0.5 h-full rounded-full overflow-hidden',
          'transition-all ease-out duration-300',
          'group-hover/theme-switch:w-[calc(50%+.66rem)] group-focus-visible/theme-switch:w-[calc(50%+.66rem)]',
          {
            'left-[calc(50%-.25rem)] group-hover/theme-switch:left-[calc(50%-.66rem)] group-focus-visible/theme-switch:left-[calc(50%-.66rem)]':
              isDark,
          },
        )}
      >
        <div
          className="
            size-full rounded-full bg-bg-base shadow-md
            transition-colors ease-out duration-300 delay-75
          "
        />
      </Thumb>
    </Root>
  );
});

export default ThemeSwitch;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/admin/components/theme-switch.tsx`.

## Structure Analysis

**Exports** (1): ThemeSwitch
**Imports** (6): @/components/theme-provider, @/constants/common, @/lib/utils, @radix-ui/react-switch, lucide-react, react

## Detailed Component Breakdown

### Component/Function: `ThemeSwitch`


## Dependencies & Imports

- `@/components/theme-provider`
- `@/constants/common`
- `@/lib/utils`
- `@radix-ui/react-switch`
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

- Potential test files: `web/src/pages/admin/components/theme-switch.tsx`, `web/src/pages/admin/components/theme-switch.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [theme-switch.tsx_kw.md](./theme-switch.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.531772*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
