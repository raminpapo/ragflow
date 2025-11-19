# File Documentation: boolean-editor.tsx

## File Metadata
- **Path**: `web/src/components/jsonjoy-builder/components/schema-editor/types/boolean-editor.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,440 bytes (3.36 KB)
- **Lines**: 116
- **Words**: 326
- **Characters**: 3,440
- **Last Modified**: 2025-11-19T02:13:24.421584
- **Extension**: `.tsx`

## Original Source

```tsx
import { Label } from '@/components/ui/label';
import { Switch } from '@/components/ui/switch';
import { useId } from 'react';
import { useTranslation } from '../../../hooks/use-translation';
import type { ObjectJSONSchema } from '../../../types/json-schema';
import { withObjectSchema } from '../../../types/json-schema';
import type { TypeEditorProps } from '../type-editor';

const BooleanEditor: React.FC<TypeEditorProps> = ({ schema, onChange }) => {
  const t = useTranslation();
  const allowTrueId = useId();
  const allowFalseId = useId();

  // Extract boolean-specific validation
  const enumValues = withObjectSchema(
    schema,
    (s) => s.enum as boolean[] | undefined,
    null,
  );

  // Determine if we have enum restrictions
  const hasRestrictions = Array.isArray(enumValues);
  const allowsTrue = !hasRestrictions || enumValues?.includes(true) || false;
  const allowsFalse = !hasRestrictions || enumValues?.includes(false) || false;

  // Handle changing the allowed values
  const handleAllowedChange = (value: boolean, allowed: boolean) => {
    let newEnum: boolean[] | undefined;

    if (allowed) {
      // If allowing this value
      if (!hasRestrictions) {
        // No current restrictions, nothing to do
        return;
      }

      if (enumValues?.includes(value)) {
        // Already allowed, nothing to do
        return;
      }

      // Add this value to enum
      newEnum = enumValues ? [...enumValues, value] : [value];

      // If both are now allowed, we can remove the enum constraint
      if (newEnum.includes(true) && newEnum.includes(false)) {
        newEnum = undefined;
      }
    } else {
      // If disallowing this value
      if (hasRestrictions && !enumValues?.includes(value)) {
        // Already disallowed, nothing to do
        return;
      }

      // Create a new enum with just the opposite value
      newEnum = [!value];
    }

    // Create a new validation object with just the type and enum
    const updatedValidation: ObjectJSONSchema = {
      type: 'boolean',
    };

    if (newEnum) {
      updatedValidation.enum = newEnum;
    } else {
      // Remove enum property if no restrictions
      onChange({ type: 'boolean' });
      return;
    }

    onChange(updatedValidation);
  };

  return (
    <div className="space-y-4">
      <div className="space-y-2 pt-2">
        <Label>Allowed Values</Label>

        <div className="space-y-3">
          <div className="flex items-center space-x-2">
            <Switch
              id={allowTrueId}
              checked={allowsTrue}
              onCheckedChange={(checked) => handleAllowedChange(true, checked)}
            />
            <Label htmlFor={allowTrueId} className="cursor-pointer">
              {t.booleanAllowTrueLabel}
            </Label>
          </div>

          <div className="flex items-center space-x-2">
            <Switch
              id={allowFalseId}
              checked={allowsFalse}
              onCheckedChange={(checked) => handleAllowedChange(false, checked)}
            />
            <Label htmlFor={allowFalseId} className="cursor-pointer">
              {t.booleanAllowFalseLabel}
            </Label>
          </div>
        </div>

        {!allowsTrue && !allowsFalse && (
          <p className="text-xs text-amber-600 mt-2">
            {t.booleanNeitherWarning}
          </p>
        )}
      </div>
    </div>
  );
};

export default BooleanEditor;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/jsonjoy-builder/components/schema-editor/types/boolean-editor.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): BooleanEditor
**Imports** (7): @/components/ui/label, @/components/ui/switch, react, ../../../hooks/use-translation, ../../../types/json-schema, ../../../types/json-schema, ../type-editor

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../../hooks/use-translation`
- `../../../types/json-schema`
- `../type-editor`
- `@/components/ui/label`
- `@/components/ui/switch`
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

- Potential test files: `web/src/components/jsonjoy-builder/components/schema-editor/types/boolean-editor.tsx`, `web/src/components/jsonjoy-builder/components/schema-editor/types/boolean-editor.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [boolean-editor.tsx_kw.md](./boolean-editor.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.131033*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
