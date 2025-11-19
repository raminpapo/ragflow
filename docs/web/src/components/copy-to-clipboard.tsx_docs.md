# File Documentation: copy-to-clipboard.tsx

## File Metadata
- **Path**: `web/src/components/copy-to-clipboard.tsx`
- **Type**: TypeScript React Component
- **Size**: 763 bytes (0.75 KB)
- **Lines**: 28
- **Words**: 73
- **Characters**: 763
- **Last Modified**: 2025-11-19T02:13:24.400584
- **Extension**: `.tsx`

## Original Source

```tsx
import { useTranslate } from '@/hooks/common-hooks';
import { CheckOutlined, CopyOutlined } from '@ant-design/icons';
import { Tooltip } from 'antd';
import { useState } from 'react';
import { CopyToClipboard as Clipboard, Props } from 'react-copy-to-clipboard';

const CopyToClipboard = ({ text }: Props) => {
  const [copied, setCopied] = useState(false);
  const { t } = useTranslate('common');

  const handleCopy = () => {
    setCopied(true);
    setTimeout(() => {
      setCopied(false);
    }, 2000);
  };

  return (
    <Tooltip title={copied ? t('copied') : t('copy')}>
      <Clipboard text={text} onCopy={handleCopy}>
        {copied ? <CheckOutlined /> : <CopyOutlined />}
      </Clipboard>
    </Tooltip>
  );
};

export default CopyToClipboard;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/copy-to-clipboard.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): CopyToClipboard
**Imports** (5): @/hooks/common-hooks, @ant-design/icons, antd, react, react-copy-to-clipboard

## Detailed Component Breakdown

### Component/Function: `CopyToClipboard`


## Dependencies & Imports

- `@/hooks/common-hooks`
- `@ant-design/icons`
- `antd`
- `react-copy-to-clipboard`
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

- Potential test files: `web/src/components/copy-to-clipboard.tsx`, `web/src/components/copy-to-clipboard.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [copy-to-clipboard.tsx_kw.md](./copy-to-clipboard.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.964916*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
