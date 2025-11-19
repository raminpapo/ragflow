# File Documentation: parsing-card.tsx

## File Metadata
- **Path**: `web/src/pages/dataset/dataset/parsing-card.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,465 bytes (2.41 KB)
- **Lines**: 96
- **Words**: 229
- **Characters**: 2,465
- **Last Modified**: 2025-11-19T02:13:24.745588
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataset/dataset/parsing-card.tsx`.

Contains 0 class(es) and approximately 4 function(s).

## Structure Analysis

**Exports** (2): PopoverContent, ParsingCard
**Imports** (5): @/components/ui/button, @/interfaces/database/document, react-i18next, react-string-replace, ./constant

## Detailed Component Breakdown

### Component/Function: `Dot`

### Component/Function: `PopoverContent`

### Component/Function: `ParsingCard`


## Dependencies & Imports

- `./constant`
- `@/components/ui/button`
- `@/interfaces/database/document`
- `react-i18next`
- `react-string-replace`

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

- Potential test files: `web/src/pages/dataset/dataset/parsing-card.tsx`, `web/src/pages/dataset/dataset/parsing-card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [parsing-card.tsx_kw.md](./parsing-card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.422359*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
