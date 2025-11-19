# File Documentation: type-dropdown.tsx

## File Metadata
- **Path**: `web/src/components/jsonjoy-builder/components/schema-editor/type-dropdown.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,772 bytes (2.71 KB)
- **Lines**: 95
- **Words**: 267
- **Characters**: 2,772
- **Last Modified**: 2025-11-19T02:13:24.420584
- **Extension**: `.tsx`

## Original Source

```tsx
import { Check, ChevronDown } from 'lucide-react';
import { useEffect, useRef, useState } from 'react';
import { useTranslation } from '../../hooks/use-translation';
import { cn, getTypeColor, getTypeLabel } from '../../lib/utils';
import type { SchemaType } from '../../types/json-schema';

export interface TypeDropdownProps {
  value: SchemaType;
  onChange: (value: SchemaType) => void;
  className?: string;
}

const typeOptions: SchemaType[] = [
  'string',
  'number',
  'boolean',
  'object',
  'array',
  'null',
];

export const TypeDropdown: React.FC<TypeDropdownProps> = ({
  value,
  onChange,
  className,
}) => {
  const t = useTranslation();
  const [isOpen, setIsOpen] = useState(false);
  const dropdownRef = useRef<HTMLDivElement>(null);

  // Close dropdown when clicking outside
  useEffect(() => {
    const handleClickOutside = (event: MouseEvent) => {
      if (
        dropdownRef.current &&
        !dropdownRef.current.contains(event.target as Node)
      ) {
        setIsOpen(false);
      }
    };

    document.addEventListener('mousedown', handleClickOutside);
    return () => {
      document.removeEventListener('mousedown', handleClickOutside);
    };
  }, []);

  return (
    <div className="relative" ref={dropdownRef}>
      <button
        type="button"
        className={cn(
          'text-xs px-3.5 py-1.5 rounded-md font-medium w-[92px] text-center flex items-center justify-between',
          getTypeColor(value),
          'hover:shadow-xs hover:ring-1 hover:ring-ring/30 active:scale-95 transition-all',
          className,
        )}
        onClick={() => setIsOpen(!isOpen)}
      >
        <span>{getTypeLabel(t, value)}</span>
        <ChevronDown size={14} className="ml-1" />
      </button>

      {isOpen && (
        <div className="absolute z-50 mt-1 w-[140px] rounded-md border bg-popover shadow-lg animate-in fade-in-50 zoom-in-95">
          <div className="py-1">
            {typeOptions.map((type) => (
              <button
                key={type}
                type="button"
                className={cn(
                  'w-full text-left px-3 py-1.5 text-xs flex items-center justify-between',
                  'hover:bg-muted/50 transition-colors',
                  value === type && 'font-medium',
                )}
                onClick={() => {
                  onChange(type);
                  setIsOpen(false);
                }}
              >
                <span className={cn('px-2 py-0.5 rounded', getTypeColor(type))}>
                  {getTypeLabel(t, type)}
                </span>
                {value === type && <Check size={14} />}
              </button>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default TypeDropdown;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/jsonjoy-builder/components/schema-editor/type-dropdown.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (3): interface, TypeDropdown, TypeDropdown
**Imports** (5): lucide-react, react, ../../hooks/use-translation, ../../lib/utils, ../../types/json-schema

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../hooks/use-translation`
- `../../lib/utils`
- `../../types/json-schema`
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

- Potential test files: `web/src/components/jsonjoy-builder/components/schema-editor/type-dropdown.tsx`, `web/src/components/jsonjoy-builder/components/schema-editor/type-dropdown.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [type-dropdown.tsx_kw.md](./type-dropdown.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.120423*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
