# File Documentation: next.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form-sheet/next.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,437 bytes (3.36 KB)
- **Lines**: 107
- **Words**: 289
- **Characters**: 3,437
- **Last Modified**: 2025-11-19T02:13:24.583586
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  Sheet,
  SheetContent,
  SheetHeader,
  SheetTitle,
} from '@/components/ui/sheet';
import { useTranslate } from '@/hooks/common-hooks';
import { IModalProps } from '@/interfaces/common';
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { cn } from '@/lib/utils';
import { lowerFirst } from 'lodash';
import { CirclePlay, X } from 'lucide-react';
import { Operator } from '../constant';
import { AgentFormContext } from '../context';
import { RunTooltip } from '../flow-tooltip';
import { useIsMcp } from '../hooks/use-is-mcp';
import OperatorIcon from '../operator-icon';
import useGraphStore from '../store';
import { needsSingleStepDebugging } from '../utils';
import { FormConfigMap } from './form-config-map';
import SingleDebugSheet from './single-debug-sheet';
import { TitleInput } from './title-input';

interface IProps {
  node?: RAGFlowNodeType;
  singleDebugDrawerVisible: IModalProps<any>['visible'];
  hideSingleDebugDrawer: IModalProps<any>['hideModal'];
  showSingleDebugDrawer: IModalProps<any>['showModal'];
  chatVisible: boolean;
}

const EmptyContent = () => <div></div>;

const FormSheet = ({
  visible,
  hideModal,
  node,
  singleDebugDrawerVisible,
  chatVisible,
  hideSingleDebugDrawer,
  showSingleDebugDrawer,
}: IModalProps<any> & IProps) => {
  const operatorName: Operator = node?.data.label as Operator;
  const clickedToolId = useGraphStore((state) => state.clickedToolId);

  const currentFormMap = FormConfigMap[operatorName];

  const OperatorForm = currentFormMap?.component ?? EmptyContent;

  const isMcp = useIsMcp(operatorName);

  const { t } = useTranslate('flow');

  return (
    <Sheet open={visible} modal={false}>
      <SheetContent
        className={cn('top-20 p-0 flex flex-col pb-20', {
          'right-[620px]': chatVisible,
        })}
        closeIcon={false}
      >
        <SheetHeader>
          <SheetTitle className="hidden"></SheetTitle>
          <section className="flex-col border-b py-2 px-5">
            <div className="flex items-center gap-2 pb-3">
              <OperatorIcon name={operatorName}></OperatorIcon>
              <TitleInput node={node}></TitleInput>
              {needsSingleStepDebugging(operatorName) && (
                <RunTooltip>
                  <CirclePlay
                    className="size-3.5 cursor-pointer"
                    onClick={showSingleDebugDrawer}
                  />
                </RunTooltip>
              )}
              <X onClick={hideModal} className="size-3.5 cursor-pointer" />
            </div>
            {isMcp || (
              <span className="text-text-secondary">
                {t(
                  `${lowerFirst(operatorName === Operator.Tool ? clickedToolId : operatorName)}Description`,
                )}
              </span>
            )}
          </section>
        </SheetHeader>
        <section className="pt-4 overflow-auto flex-1">
          {visible && (
            <AgentFormContext.Provider value={node}>
              <OperatorForm node={node} key={node?.id}></OperatorForm>
            </AgentFormContext.Provider>
          )}
        </section>
      </SheetContent>
      {singleDebugDrawerVisible && (
        <SingleDebugSheet
          visible={singleDebugDrawerVisible}
          hideModal={hideSingleDebugDrawer}
          componentId={node?.id}
        ></SingleDebugSheet>
      )}
    </Sheet>
  );
};

export default FormSheet;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form-sheet/next.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): FormSheet
**Imports** (16): @/hooks/common-hooks, @/interfaces/common, @/interfaces/database/flow, @/lib/utils, lodash, lucide-react, ../constant, ../context, ../flow-tooltip, ../hooks/use-is-mcp, ../operator-icon, ../store, ../utils, ./form-config-map, ./single-debug-sheet, ./title-input

## Detailed Component Breakdown

### Component/Function: `EmptyContent`

### Component/Function: `FormSheet`

### Component/Function: `OperatorForm`


## Dependencies & Imports

- `../constant`
- `../context`
- `../flow-tooltip`
- `../hooks/use-is-mcp`
- `../operator-icon`
- `../store`
- `../utils`
- `./form-config-map`
- `./single-debug-sheet`
- `./title-input`
- `@/hooks/common-hooks`
- `@/interfaces/common`
- `@/interfaces/database/flow`
- `@/lib/utils`
- `lodash`
- `lucide-react`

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

- Potential test files: `web/src/pages/agent/form-sheet/next.tsx`, `web/src/pages/agent/form-sheet/next.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

16 keywords identified. See [next.tsx_kw.md](./next.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.853227*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
