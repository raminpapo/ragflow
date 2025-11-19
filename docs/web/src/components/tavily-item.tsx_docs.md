# Documentation: tavily-item.tsx

**Path**: `web/src/components/tavily-item.tsx`  
**Lines**: 29  
**Size**: 774 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useTranslate } from '@/hooks/common-hooks';
import { Form, Input, Typography } from 'antd';

interface IProps {
  name?: string | string[];
}

export function TavilyItem({
  name = ['prompt_config', 'tavily_api_key'],
}: IProps) {
  const { t } = useTranslate('chat');

  return (
    <Form.Item label={'Tavily API Key'} tooltip={t('tavilyApiKeyTip')}>
      <div className="flex flex-col gap-1">
        <Form.Item name={name} noStyle>
          <Input.Password
            placeholder={t('tavilyApiKeyMessage')}
            autoComplete="new-password"
          />
        </Form.Item>
        <Typography.Link href="https://app.tavily.com/home" target={'_blank'}>
          {t('tavilyApiKeyHelp')}
        </Typography.Link>
      </div>
    </Form.Item>
  );
}

```

## Overview

**Imports** (2 total):
```typescript
import { useTranslate } from '@/hooks/common-hooks';
import { Form, Input, Typography } from 'antd';
```

**Interfaces** (1): IProps

**Functions/Constants** (1): TavilyItem


## Detailed Component Walkthrough

### `TavilyItem`
**Type**: Function/Component
**Parameters**: `{
  name = ['prompt_config', 'tavily_api_key'],
}: IProps`


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/common-hooks, antd

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_tavily-item.tsx`, `tavily-item_test.tsx`