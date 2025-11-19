# File Documentation: schema-type-selector.tsx

## File Metadata
- **Path**: `web/src/components/jsonjoy-builder/components/schema-editor/schema-type-selector.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,039 bytes (1.99 KB)
- **Lines**: 82
- **Words**: 192
- **Characters**: 2,039
- **Last Modified**: 2025-11-19T02:13:24.419584
- **Extension**: `.tsx`

## Original Source

```tsx
import type { FC } from 'react';
import { useTranslation } from '../../hooks/use-translation';
import type { Translation } from '../../i18n/translation-keys';
import { cn } from '../../lib/utils';
import type { SchemaType } from '../../types/json-schema';

interface SchemaTypeSelectorProps {
  id?: string;
  value: SchemaType;
  onChange: (value: SchemaType) => void;
}

interface TypeOption {
  id: SchemaType;
  label: keyof Translation;
  description: keyof Translation;
}

const typeOptions: TypeOption[] = [
  {
    id: 'string',
    label: 'fieldTypeTextLabel',
    description: 'fieldTypeTextDescription',
  },
  {
    id: 'number',
    label: 'fieldTypeNumberLabel',
    description: 'fieldTypeNumberDescription',
  },
  {
    id: 'boolean',
    label: 'fieldTypeBooleanLabel',
    description: 'fieldTypeBooleanDescription',
  },
  {
    id: 'object',
    label: 'fieldTypeObjectLabel',
    description: 'fieldTypeObjectDescription',
  },
  {
    id: 'array',
    label: 'fieldTypeArrayLabel',
    description: 'fieldTypeArrayDescription',
  },
];

const SchemaTypeSelector: FC<SchemaTypeSelectorProps> = ({
  id,
  value,
  onChange,
}) => {
  const t = useTranslation();
  return (
    <div
      id={id}
      className="grid grid-cols-1 xs:grid-cols-2 md:grid-cols-3 gap-2"
    >
      {typeOptions.map((type) => (
        <button
          type="button"
          key={type.id}
          title={t[type.description]}
          className={cn(
            'p-2.5 rounded-lg border-2 text-left transition-all duration-200',
            value === type.id
              ? 'border-primary bg-primary/5 shadow-xs'
              : 'border-border hover:border-primary/30 hover:bg-secondary',
          )}
          onClick={() => onChange(type.id)}
        >
          <div className="font-medium text-sm">{t[type.label]}</div>
          <div className="text-xs text-muted-foreground line-clamp-1">
            {t[type.description]}
          </div>
        </button>
      ))}
    </div>
  );
};

export default SchemaTypeSelector;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/jsonjoy-builder/components/schema-editor/schema-type-selector.tsx`.

## Structure Analysis

**Exports** (1): SchemaTypeSelector
**Imports** (5): react, ../../hooks/use-translation, ../../i18n/translation-keys, ../../lib/utils, ../../types/json-schema

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../hooks/use-translation`
- `../../i18n/translation-keys`
- `../../lib/utils`
- `../../types/json-schema`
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

- Potential test files: `web/src/components/jsonjoy-builder/components/schema-editor/schema-type-selector.tsx`, `web/src/components/jsonjoy-builder/components/schema-editor/schema-type-selector.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [schema-type-selector.tsx_kw.md](./schema-type-selector.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.114357*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
