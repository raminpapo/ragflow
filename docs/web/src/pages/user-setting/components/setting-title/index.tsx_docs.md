# Documentation: index.tsx

**Path**: `web/src/pages/user-setting/components/setting-title/index.tsx`  
**Lines**: 41  
**Size**: 929 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { useTranslate } from '@/hooks/common-hooks';
import { SettingOutlined } from '@ant-design/icons';
import { Button, Flex, Typography } from 'antd';

const { Title, Paragraph } = Typography;

interface IProps {
  title: string;
  description: string;
  showRightButton?: boolean;
  clickButton?: () => void;
}

const SettingTitle = ({
  title,
  description,
  clickButton,
  showRightButton = false,
}: IProps) => {
  const { t } = useTranslate('setting');

  return (
    <Flex align="center" justify={'space-between'}>
      <div>
        <Title level={5}>{title}</Title>
        <Paragraph>{description}</Paragraph>
      </div>
      {showRightButton && (
        <Button type={'primary'} onClick={clickButton}>
          <Flex align="center" gap={4}>
            <SettingOutlined />
            {t('systemModelSettings')}
          </Flex>
        </Button>
      )}
    </Flex>
  );
};

export default SettingTitle;

```

## Overview

**Imports** (3 total):
```typescript
import { useTranslate } from '@/hooks/common-hooks';
import { SettingOutlined } from '@ant-design/icons';
import { Button, Flex, Typography } from 'antd';
```

**Interfaces** (1): IProps

**Functions/Constants** (1): SettingTitle


## Detailed Component Walkthrough

### `SettingTitle`
**Type**: Function/Component
**Parameters**: `{
  title,
  description,
  clickButton,
  showRightButton = false,
}: IProps`


## Dependencies and Relationships

**External Dependencies** (3): @/hooks/common-hooks, @ant-design/icons, antd

**Related Files in `web/src/pages/user-setting/components/setting-title/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`