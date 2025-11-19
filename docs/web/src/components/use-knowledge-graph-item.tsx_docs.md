# Documentation: use-knowledge-graph-item.tsx

**Path**: `web/src/components/use-knowledge-graph-item.tsx`  
**Lines**: 41  
**Size**: 869 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Form, Switch } from 'antd';
import { useTranslation } from 'react-i18next';
import { SwitchFormField } from './switch-fom-field';

type IProps = {
  filedName: string[] | string;
};

export function UseKnowledgeGraphItem({ filedName }: IProps) {
  const { t } = useTranslation();

  return (
    <Form.Item
      label={t('chat.useKnowledgeGraph')}
      tooltip={t('chat.useKnowledgeGraphTip')}
      name={filedName}
      initialValue={false}
    >
      <Switch></Switch>
    </Form.Item>
  );
}

interface UseKnowledgeGraphFormFieldProps {
  name: string;
}

export function UseKnowledgeGraphFormField({
  name,
}: UseKnowledgeGraphFormFieldProps) {
  const { t } = useTranslation();

  return (
    <SwitchFormField
      name={name}
      label={t('chat.useKnowledgeGraph')}
      tooltip={t('chat.useKnowledgeGraphTip')}
    ></SwitchFormField>
  );
}

```

## Overview

**Imports** (3 total):
```typescript
import { Form, Switch } from 'antd';
import { useTranslation } from 'react-i18next';
import { SwitchFormField } from './switch-fom-field';
```

**Interfaces** (1): UseKnowledgeGraphFormFieldProps

**Type Definitions** (1): IProps

**Functions/Constants** (2): UseKnowledgeGraphItem, UseKnowledgeGraphFormField


## Detailed Component Walkthrough

### `UseKnowledgeGraphItem`
**Type**: Function/Component
**Parameters**: `{ filedName }: IProps`

### `UseKnowledgeGraphFormField`
**Type**: Function/Component
**Parameters**: `{
  name,
}: UseKnowledgeGraphFormFieldProps`


## Dependencies and Relationships

**External Dependencies** (2): antd, react-i18next
**Relative Imports** (1): ./switch-fom-field

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-knowledge-graph-item.tsx`, `use-knowledge-graph-item_test.tsx`