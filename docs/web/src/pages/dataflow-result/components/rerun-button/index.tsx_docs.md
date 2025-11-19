# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/dataflow-result/components/rerun-button/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,712 bytes (1.67 KB)
- **Lines**: 58
- **Words**: 155
- **Characters**: 1,712
- **Last Modified**: 2025-11-19T02:13:24.723587
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataflow-result/components/rerun-button/index.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): RerunButton
**Imports** (6): @/components/originui/timeline, @/components/svg-icon, @/components/ui/button, @/components/ui/modal/modal, lucide-react, react-i18next

## Detailed Component Breakdown

### Component/Function: `RerunButton`


## Dependencies & Imports

- `@/components/originui/timeline`
- `@/components/svg-icon`
- `@/components/ui/button`
- `@/components/ui/modal/modal`
- `lucide-react`
- `react-i18next`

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

- Potential test files: `web/src/pages/dataflow-result/components/rerun-button/index.tsx`, `web/src/pages/dataflow-result/components/rerun-button/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.179056*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
