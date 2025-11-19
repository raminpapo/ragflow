# File Documentation: delete-source-modal.tsx

## File Metadata
- **Path**: `web/src/pages/user-setting/data-source/component/delete-source-modal.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,363 bytes (2.31 KB)
- **Lines**: 81
- **Words**: 208
- **Characters**: 2,363
- **Last Modified**: 2025-11-19T02:13:24.811588
- **Extension**: `.tsx`

## Original Source

```tsx
import { Button } from '@/components/ui/button';
import { Modal, ModalType } from '@/components/ui/modal/modal';
import { t } from 'i18next';
import { DataSourceInfo } from '../contant';
import { IDataSourceBase } from '../interface';

export type IDelSourceModalProps<T> = Partial<ModalType> & {
  data?: T;
  type?: 'delete' | 'unlink';
  onOk?: (data?: T) => void;
};

export const delSourceModal = <T extends IDataSourceBase>(
  props: IDelSourceModalProps<T>,
) => {
  const { data, onOk, type = 'delete', ...otherProps } = props;
  console.log('data', data);
  const config = {
    title:
      type === 'delete'
        ? t('setting.deleteSourceModalTitle')
        : t('dataflowParser.unlinkSourceModalTitle'),
    content: (
      <div className="px-2 py-6">
        <div className="flex items-center gap-1 p-2 border border-border-button rounded-md mb-3">
          <div className="w-6 h-6 flex-shrink-0">
            {data?.source ? DataSourceInfo[data?.source].icon : ''}
          </div>
          <div>{data?.name}</div>
        </div>
        {type === 'delete' ? (
          <div
            className="text-sm text-text-secondary"
            dangerouslySetInnerHTML={{
              __html: t('setting.deleteSourceModalContent'),
            }}
          ></div>
        ) : (
          <div
            className="text-sm text-text-secondary"
            dangerouslySetInnerHTML={{
              __html: t('dataflowParser.unlinkSourceModalContent'),
            }}
          />
        )}
      </div>
    ),
    confirmText:
      type === 'delete'
        ? t('setting.deleteSourceModalConfirmText')
        : t('dataflowParser.unlinkSourceModalConfirmText'),
  };
  Modal.show({
    visible: true,
    className: '!w-[560px]',
    ...otherProps,
    title: config.title,
    children: config.content,
    onVisibleChange: () => {
      Modal.hide();
    },
    footer: (
      <div className="flex justify-end gap-2">
        <Button variant={'outline'} onClick={() => Modal.hide()}>
          {t('dataflowParser.changeStepModalCancelText')}
        </Button>
        <Button
          variant={'secondary'}
          className="!bg-state-error text-text-base"
          onClick={() => {
            onOk?.(data);
            Modal.hide();
          }}
        >
          {config.confirmText}
        </Button>
      </div>
    ),
  });
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/user-setting/data-source/component/delete-source-modal.tsx`.

## Structure Analysis

**Exports** (2): type, delSourceModal
**Imports** (5): @/components/ui/button, @/components/ui/modal/modal, i18next, ../contant, ../interface

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../contant`
- `../interface`
- `@/components/ui/button`
- `@/components/ui/modal/modal`
- `i18next`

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

- Potential test files: `web/src/pages/user-setting/data-source/component/delete-source-modal.tsx`, `web/src/pages/user-setting/data-source/component/delete-source-modal.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [delete-source-modal.tsx_kw.md](./delete-source-modal.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.069624*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
