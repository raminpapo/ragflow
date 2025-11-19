# Documentation: parsing-card.tsx

**Path**: `web/src/pages/dataset/dataset/parsing-card.tsx`  
**Lines**: 96  
**Size**: 2465 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { Button } from '@/components/ui/button';
import { IDocumentInfo } from '@/interfaces/database/document';
import { useTranslation } from 'react-i18next';
import reactStringReplace from 'react-string-replace';
import { RunningStatus, RunningStatusMap } from './constant';

interface IProps {
  record: IDocumentInfo;
  handleShowLog?: (record: IDocumentInfo) => void;
}

function Dot({ run }: { run: RunningStatus }) {
  const runningStatus = RunningStatusMap[run];
  return (
    <span
      className={'size-1 inline-block rounded'}
      style={{ backgroundColor: runningStatus.color }}
    ></span>
  );
}

export const PopoverContent = ({ record }: IProps) => {
  const { t } = useTranslation();
  const label = t(`knowledgeDetails.runningStatus${record.run}`);

  const replaceText = (text: string) => {
    // Remove duplicate \n
    const nextText = text.replace(/(\n)\1+/g, '$1');

    const replacedText = reactStringReplace(
      nextText,
      /(\[ERROR\].+\s)/g,
      (match, i) => {
        return (
          <span key={i} className={'text-red-600'}>
            {match}
          </span>
        );
      },
    );

    return replacedText;
  };

  const items = [
    {
      key: 'process_begin_at',
      label: t('knowledgeDetails.processBeginAt'),
      children: record.process_begin_at,
    },
    {
      key: 'knowledgeDetails.process_duration',
      label: t('processDuration'),
      children: `${record.process_duration.toFixed(2)} s`,
    },
    {
      key: 'progress_msg',
      label: t('knowledgeDetails.progressMsg'),
      children: replaceText(record.progress_msg.trim()),
    },
  ];

  return (
    <section>
      <div className="flex gap-2 items-center pb-2">
        <Dot run={record.run}></Dot> {label}
      </div>
      <div className="flex flex-col max-h-[50vh] overflow-auto">
        {items.map((x, idx) => {
          return (
            <div key={x.key} className={idx < 2 ? 'flex gap-2' : ''}>
              <b>{x.label}:</b>
              <div className={'w-full  whitespace-pre-line text-wrap '}>
                {x.children}
              </div>
            </div>
          );
        })}
      </div>
    </section>
  );
};

export function ParsingCard({ record, handleShowLog }: IProps) {
  return (
    <Button
      variant={'transparent'}
      className="border-none"
      size={'sm'}
      onClick={() => handleShowLog?.(record)}
    >
      <Dot run={record.run}></Dot>
    </Button>
  );
}

```

## Overview

**Imports** (5 total):
```typescript
import { Button } from '@/components/ui/button';
import { IDocumentInfo } from '@/interfaces/database/document';
import { useTranslation } from 'react-i18next';
import reactStringReplace from 'react-string-replace';
import { RunningStatus, RunningStatusMap } from './constant';
```

**Interfaces** (1): IProps

**Functions/Constants** (9): Dot, runningStatus, PopoverContent, label, replaceText, nextText, replacedText, items, ParsingCard


## Detailed Component Walkthrough

### `Dot`
**Type**: Function/Component
**Parameters**: `{ run }: { run: RunningStatus }`

### `PopoverContent`
**Type**: Function/Component
**Parameters**: `{ record }: IProps`

### `replaceText`
**Type**: Function/Component
**Parameters**: `text: string`

### `ParsingCard`
**Type**: Function/Component
**Parameters**: `{ record, handleShowLog }: IProps`


## Dependencies and Relationships

**External Dependencies** (4): @/components/ui/button, @/interfaces/database/document, react-i18next, react-string-replace
**Relative Imports** (1): ./constant

**Related Files in `web/src/pages/dataset/dataset/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_parsing-card.tsx`, `parsing-card_test.tsx`