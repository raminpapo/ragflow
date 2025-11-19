# File Documentation: schema-field-list.tsx

## File Metadata
- **Path**: `web/src/components/jsonjoy-builder/components/schema-editor/schema-field-list.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,837 bytes (3.75 KB)
- **Lines**: 131
- **Words**: 343
- **Characters**: 3,837
- **Last Modified**: 2025-11-19T02:13:24.418584
- **Extension**: `.tsx`

## Original Source

```tsx
import { useMemo, type FC } from 'react';
import { useTranslation } from '../../hooks/use-translation';
import { getSchemaProperties } from '../../lib/schema-editor';
import type {
  JSONSchema as JSONSchemaType,
  NewField,
  ObjectJSONSchema,
  SchemaType,
} from '../../types/json-schema';
import { buildValidationTree } from '../../types/validation';
import SchemaPropertyEditor from './schema-property-editor';

interface SchemaFieldListProps {
  schema: JSONSchemaType;
  onAddField: (newField: NewField) => void;
  onEditField: (name: string, updatedField: NewField) => void;
  onDeleteField: (name: string) => void;
}

const SchemaFieldList: FC<SchemaFieldListProps> = ({
  schema,
  onEditField,
  onDeleteField,
}) => {
  const t = useTranslation();

  // Get the properties from the schema
  const properties = getSchemaProperties(schema);

  // Get schema type as a valid SchemaType
  const getValidSchemaType = (propSchema: JSONSchemaType): SchemaType => {
    if (typeof propSchema === 'boolean') return 'object';

    // Handle array of types by picking the first one
    const type = propSchema.type;
    if (Array.isArray(type)) {
      return type[0] || 'object';
    }

    return type || 'object';
  };

  // Handle field name change (generates an edit event)
  const handleNameChange = (oldName: string, newName: string) => {
    const property = properties.find((prop) => prop.name === oldName);
    if (!property) return;

    onEditField(oldName, {
      name: newName,
      type: getValidSchemaType(property.schema),
      description:
        typeof property.schema === 'boolean'
          ? ''
          : property.schema.description || '',
      required: property.required,
      validation:
        typeof property.schema === 'boolean'
          ? { type: 'object' }
          : property.schema,
    });
  };

  // Handle required status change
  const handleRequiredChange = (name: string, required: boolean) => {
    const property = properties.find((prop) => prop.name === name);
    if (!property) return;

    onEditField(name, {
      name,
      type: getValidSchemaType(property.schema),
      description:
        typeof property.schema === 'boolean'
          ? ''
          : property.schema.description || '',
      required,
      validation:
        typeof property.schema === 'boolean'
          ? { type: 'object' }
          : property.schema,
    });
  };

  // Handle schema change
  const handleSchemaChange = (
    name: string,
    updatedSchema: ObjectJSONSchema,
  ) => {
    const property = properties.find((prop) => prop.name === name);
    if (!property) return;

    const type = updatedSchema.type || 'object';
    // Ensure we're using a single type, not an array of types
    const validType = Array.isArray(type) ? type[0] || 'object' : type;

    onEditField(name, {
      name,
      type: validType,
      description: updatedSchema.description || '',
      required: property.required,
      validation: updatedSchema,
    });
  };

  const validationTree = useMemo(
    () => buildValidationTree(schema, t),
    [schema, t],
  );

  return (
    <div className="space-y-2 animate-in">
      {properties.map((property) => (
        <SchemaPropertyEditor
          key={property.name}
          name={property.name}
          schema={property.schema}
          required={property.required}
          validationNode={validationTree.children[property.name] ?? undefined}
          onDelete={() => onDeleteField(property.name)}
          onNameChange={(newName) => handleNameChange(property.name, newName)}
          onRequiredChange={(required) =>
            handleRequiredChange(property.name, required)
          }
          onSchemaChange={(schema) => handleSchemaChange(property.name, schema)}
        />
      ))}
    </div>
  );
};

export default SchemaFieldList;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/jsonjoy-builder/components/schema-editor/schema-field-list.tsx`.

Contains 0 class(es) and approximately 4 function(s).

## Structure Analysis

**Exports** (1): SchemaFieldList
**Imports** (5): react, ../../hooks/use-translation, ../../lib/schema-editor, ../../types/validation, ./schema-property-editor

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../hooks/use-translation`
- `../../lib/schema-editor`
- `../../types/validation`
- `./schema-property-editor`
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

- Potential test files: `web/src/components/jsonjoy-builder/components/schema-editor/schema-field-list.tsx`, `web/src/components/jsonjoy-builder/components/schema-editor/schema-field-list.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

15 keywords identified. See [schema-field-list.tsx_kw.md](./schema-field-list.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.104439*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
