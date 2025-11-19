# Documentation: entity-types-item.tsx

**Path**: `web/src/components/entity-types-item.tsx`  
**Lines**: 34  
**Size**: 631 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useTranslate } from '@/hooks/common-hooks';
import { Form } from 'antd';
import EditTag from './edit-tag';

const initialEntityTypes = [
  'organization',
  'person',
  'geo',
  'event',
  'category',
];

type IProps = {
  field?: string[];
};

const EntityTypesItem = ({
  field = ['parser_config', 'entity_types'],
}: IProps) => {
  const { t } = useTranslate('knowledgeConfiguration');
  return (
    <Form.Item
      name={field}
      label={t('entityTypes')}
      rules={[{ required: true }]}
      initialValue={initialEntityTypes}
    >
      <EditTag />
    </Form.Item>
  );
};

export default EntityTypesItem;

```

## Overview

**Imports** (3 total):
```typescript
import { useTranslate } from '@/hooks/common-hooks';
import { Form } from 'antd';
import EditTag from './edit-tag';
```

**Type Definitions** (1): IProps

**Functions/Constants** (2): initialEntityTypes, EntityTypesItem


## Detailed Component Walkthrough

### `EntityTypesItem`
**Type**: Function/Component
**Parameters**: `{
  field = ['parser_config', 'entity_types'],
}: IProps`


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/common-hooks, antd
**Relative Imports** (1): ./edit-tag

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_entity-types-item.tsx`, `entity-types-item_test.tsx`