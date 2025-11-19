# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/user-setting/components/setting-title/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 929 bytes (0.91 KB)
- **Lines**: 41
- **Words**: 81
- **Characters**: 929
- **Last Modified**: 2025-11-19T02:13:24.809588
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/user-setting/components/setting-title/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): SettingTitle
**Imports** (3): @/hooks/common-hooks, @ant-design/icons, antd

## Detailed Component Breakdown

### Component/Function: `SettingTitle`


## Dependencies & Imports

- `@/hooks/common-hooks`
- `@ant-design/icons`
- `antd`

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

- Potential test files: `web/src/pages/user-setting/components/setting-title/index.tsx`, `web/src/pages/user-setting/components/setting-title/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.053962*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
