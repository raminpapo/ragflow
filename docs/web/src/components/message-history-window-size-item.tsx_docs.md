# Documentation: message-history-window-size-item.tsx

**Path**: `web/src/components/message-history-window-size-item.tsx`  
**Lines**: 56  
**Size**: 1321 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Form, InputNumber } from 'antd';
import { useFormContext } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from './ui/form';
import { NumberInput } from './ui/input';

const MessageHistoryWindowSizeItem = ({
  initialValue,
}: {
  initialValue: number;
}) => {
  const { t } = useTranslation();

  return (
    <Form.Item
      name={'message_history_window_size'}
      label={t('flow.messageHistoryWindowSize')}
      initialValue={initialValue}
      tooltip={t('flow.messageHistoryWindowSizeTip')}
    >
      <InputNumber style={{ width: '100%' }} />
    </Form.Item>
  );
};

export default MessageHistoryWindowSizeItem;

export function MessageHistoryWindowSizeFormField() {
  const form = useFormContext();
  const { t } = useTranslation();

  return (
    <FormField
      control={form.control}
      name={'message_history_window_size'}
      render={({ field }) => (
        <FormItem>
          <FormLabel tooltip={t('flow.messageHistoryWindowSizeTip')}>
            {t('flow.messageHistoryWindowSize')}
          </FormLabel>
          <FormControl>
            <NumberInput {...field}></NumberInput>
          </FormControl>
          <FormMessage />
        </FormItem>
      )}
    />
  );
}

```

## Overview

**Imports** (5 total):
```typescript
import { Form, InputNumber } from 'antd';
import { useFormContext } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import {
import { NumberInput } from './ui/input';
```

**Functions/Constants** (3): MessageHistoryWindowSizeItem, MessageHistoryWindowSizeFormField, form


## Detailed Component Walkthrough

### `MessageHistoryWindowSizeItem`
**Type**: Function/Component
**Parameters**: `{
  initialValue,
}: {
  initialValue: number;
}`

### `MessageHistoryWindowSizeFormField`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (3): antd, react-hook-form, react-i18next
**Relative Imports** (1): ./ui/input

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_message-history-window-size-item.tsx`, `message-history-window-size-item_test.tsx`