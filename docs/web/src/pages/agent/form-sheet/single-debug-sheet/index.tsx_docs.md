# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form-sheet/single-debug-sheet/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,847 bytes (2.78 KB)
- **Lines**: 90
- **Words**: 255
- **Characters**: 2,847
- **Last Modified**: 2025-11-19T02:13:24.584586
- **Extension**: `.tsx`

## Original Source

```tsx
import CopyToClipboard from '@/components/copy-to-clipboard';
import { Sheet, SheetContent, SheetHeader } from '@/components/ui/sheet';
import { useDebugSingle, useFetchInputForm } from '@/hooks/use-agent-request';
import { IModalProps } from '@/interfaces/common';
import { cn } from '@/lib/utils';
import { isEmpty } from 'lodash';
import { X } from 'lucide-react';
import { useCallback, useMemo } from 'react';
import { useTranslation } from 'react-i18next';
import JsonView from 'react18-json-view';
import 'react18-json-view/src/style.css';
import DebugContent from '../../debug-content';
import { transferInputsArrayToObject } from '../../form/begin-form/use-watch-change';
import { buildBeginInputListFromObject } from '../../form/begin-form/utils';

interface IProps {
  componentId?: string;
}

const SingleDebugSheet = ({
  componentId,
  visible,
  hideModal,
}: IModalProps<any> & IProps) => {
  const { t } = useTranslation();
  const inputForm = useFetchInputForm(componentId);
  const { debugSingle, data, loading } = useDebugSingle();

  const list = useMemo(() => {
    return buildBeginInputListFromObject(inputForm);
  }, [inputForm]);

  const onOk = useCallback(
    (nextValues: any[]) => {
      if (componentId) {
        debugSingle({
          component_id: componentId,
          params: transferInputsArrayToObject(nextValues),
        });
      }
    },
    [componentId, debugSingle],
  );

  const content = JSON.stringify(data, null, 2);

  return (
    <Sheet open={visible} modal={false}>
      <SheetContent className="top-20 p-0" closeIcon={false}>
        <SheetHeader className="py-2 px-5">
          <div className="flex justify-between ">
            {t('flow.testRun')}
            <X onClick={hideModal} className="cursor-pointer" />
          </div>
        </SheetHeader>
        <section className="overflow-y-auto pt-4 px-5">
          <DebugContent
            parameters={list}
            ok={onOk}
            isNext={false}
            loading={loading}
            submitButtonDisabled={list.length === 0}
          ></DebugContent>
          {!isEmpty(data) ? (
            <div
              className={cn('mt-4 rounded-md border', {
                [`border-state-error`]: !isEmpty(data._ERROR),
              })}
            >
              <div className="flex justify-between p-2">
                <span>JSON</span>
                <CopyToClipboard text={content}></CopyToClipboard>
              </div>
              <JsonView
                src={data}
                displaySize
                collapseStringsAfterLength={100000000000}
                className="w-full h-[800px] break-words overflow-auto p-2"
                dark
              />
            </div>
          ) : null}
        </section>
      </SheetContent>
    </Sheet>
  );
};

export default SingleDebugSheet;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form-sheet/single-debug-sheet/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): SingleDebugSheet
**Imports** (13): @/components/copy-to-clipboard, @/components/ui/sheet, @/hooks/use-agent-request, @/interfaces/common, @/lib/utils, lodash, lucide-react, react, react-i18next, react18-json-view, ../../debug-content, ../../form/begin-form/use-watch-change, ../../form/begin-form/utils

## Detailed Component Breakdown

### Component/Function: `SingleDebugSheet`


## Dependencies & Imports

- `../../debug-content`
- `../../form/begin-form/use-watch-change`
- `../../form/begin-form/utils`
- `@/components/copy-to-clipboard`
- `@/components/ui/sheet`
- `@/hooks/use-agent-request`
- `@/interfaces/common`
- `@/lib/utils`
- `lodash`
- `lucide-react`
- `react-i18next`
- `react18-json-view`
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

- Potential test files: `web/src/pages/agent/form-sheet/single-debug-sheet/index.tsx`, `web/src/pages/agent/form-sheet/single-debug-sheet/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.857025*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
