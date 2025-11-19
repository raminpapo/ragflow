# Documentation: copy-to-clipboard.tsx

**Path**: `web/src/components/copy-to-clipboard.tsx`  
**Lines**: 28  
**Size**: 763 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (5 total):
```typescript
import { useTranslate } from '@/hooks/common-hooks';
import { CheckOutlined, CopyOutlined } from '@ant-design/icons';
import { Tooltip } from 'antd';
import { useState } from 'react';
import { CopyToClipboard as Clipboard, Props } from 'react-copy-to-clipboard';
```

**Functions/Constants** (2): CopyToClipboard, handleCopy


## Detailed Component Walkthrough

### `CopyToClipboard`
**Type**: Function/Component
**Parameters**: `{ text }: Props`

### `handleCopy`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (5): @/hooks/common-hooks, @ant-design/icons, antd, react, react-copy-to-clipboard

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_copy-to-clipboard.tsx`, `copy-to-clipboard_test.tsx`