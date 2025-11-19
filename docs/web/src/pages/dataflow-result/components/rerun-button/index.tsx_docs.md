# Documentation: index.tsx

**Path**: `web/src/pages/dataflow-result/components/rerun-button/index.tsx`  
**Lines**: 58  
**Size**: 1712 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { TimelineNode } from '@/components/originui/timeline';
import SvgIcon from '@/components/svg-icon';
import { Button } from '@/components/ui/button';
import { Modal } from '@/components/ui/modal/modal';
import { CircleAlert } from 'lucide-react';
import { useTranslation } from 'react-i18next';
interface RerunButtonProps {
  className?: string;
  step?: TimelineNode;
  onRerun?: () => void;
  loading?: boolean;
}
const RerunButton = (props: RerunButtonProps) => {
  const { className, step, onRerun, loading } = props;
  const { t } = useTranslation();
  const clickFunc = () => {
    console.log('click rerun button');
    Modal.show({
      visible: true,
      className: '!w-[560px]',
      title: t('dataflowParser.confirmRerun'),
      children: (
        <div
          dangerouslySetInnerHTML={{
            __html: t('dataflowParser.confirmRerunModalContent', {
              step: step?.title,
            }),
          }}
        ></div>
      ),
      okText: t('modal.okText'),
      cancelText: t('modal.cancelText'),
      onVisibleChange: (visible: boolean) => {
        if (!visible) {
          Modal.destroy();
        } else {
          onRerun?.();
          Modal.destroy();
        }
      },
    });
  };
  return (
    <div className="flex flex-col gap-2">
      <div className="text-xs text-text-primary flex items-center gap-1">
        <CircleAlert color="#d29e2d" strokeWidth={1} size={12} />
        {t('dataflowParser.rerunFromCurrentStepTip')}
      </div>
      <Button onClick={clickFunc} disabled={loading}>
        <SvgIcon name="rerun" width={16} />
        {t('dataflowParser.rerunFromCurrentStep')}
      </Button>
    </div>
  );
};

export default RerunButton;

```

## Overview

**Imports** (6 total):
```typescript
import { TimelineNode } from '@/components/originui/timeline';
import SvgIcon from '@/components/svg-icon';
import { Button } from '@/components/ui/button';
import { Modal } from '@/components/ui/modal/modal';
import { CircleAlert } from 'lucide-react';
import { useTranslation } from 'react-i18next';
```

**Interfaces** (1): RerunButtonProps

**Functions/Constants** (2): RerunButton, clickFunc


## Detailed Component Walkthrough

### `RerunButton`
**Type**: Function/Component
**Parameters**: `props: RerunButtonProps`

### `clickFunc`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (6): @/components/originui/timeline, @/components/svg-icon, @/components/ui/button, @/components/ui/modal/modal, lucide-react, react-i18next

**Related Files in `web/src/pages/dataflow-result/components/rerun-button/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`