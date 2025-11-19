# File Documentation: json-parser.tsx

## File Metadata
- **Path**: `web/src/pages/dataflow-result/components/parse-editer/json-parser.tsx`
- **Type**: TypeScript React Component
- **Size**: 4,407 bytes (4.30 KB)
- **Lines**: 147
- **Words**: 326
- **Characters**: 4,407
- **Last Modified**: 2025-11-19T02:13:24.722587
- **Extension**: `.tsx`

## Original Source

```tsx
import { Checkbox } from '@/components/ui/checkbox';
import { cn } from '@/lib/utils';
import { isArray } from 'lodash';
import { useCallback, useEffect, useMemo } from 'react';
import { ChunkTextMode } from '../../constant';
import styles from '../../index.less';
import { IChunk } from '../../interface';
import { useParserInit } from './hook';
import { IJsonContainerProps } from './interface';
export const parserKeyMap = {
  json: 'text',
  chunks: 'text',
} as const;

export const ArrayContainer = (props: IJsonContainerProps) => {
  const {
    initialValue,
    isChunck,
    handleCheck,
    selectedChunkIds,
    onSave,
    className,
    textMode,
    clickChunk,
    isReadonly,
  } = props;

  const { content, activeEditIndex, setActiveEditIndex, editDivRef } =
    useParserInit({ initialValue });

  const parserKey = useMemo(() => {
    const key =
      content.key === 'chunks' && content.params.field_name
        ? content.params.field_name
        : parserKeyMap[content.key as keyof typeof parserKeyMap];
    return key;
  }, [content]);

  const handleEdit = useCallback(
    (e?: any, index?: number) => {
      setActiveEditIndex(index);
    },
    [setActiveEditIndex],
  );

  const handleSave = useCallback(
    (e: any) => {
      if (Array.isArray(content.value)) {
        const saveData = {
          ...content,
          value: content.value?.map((item, index) => {
            if (index === activeEditIndex) {
              return {
                ...item,
                [parserKey]: e.target.textContent || '',
              };
            } else {
              return item;
            }
          }),
        };
        onSave(saveData as any);
      }
      setActiveEditIndex(undefined);
    },
    [content, onSave, activeEditIndex, parserKey, setActiveEditIndex],
  );

  useEffect(() => {
    if (activeEditIndex !== undefined && editDivRef.current) {
      editDivRef.current.focus();
      if (typeof content.value !== 'string') {
        editDivRef.current.textContent =
          content.value[activeEditIndex][parserKey];
      }
    }
  }, [editDivRef, activeEditIndex, content, parserKey]);

  return (
    <>
      {isArray(content.value) &&
        content.value?.map((item, index) => {
          if (
            item[parserKeyMap[content.key as keyof typeof parserKeyMap]] === ''
          ) {
            return null;
          }
          return (
            <section
              key={index}
              className={cn(
                isChunck
                  ? 'bg-bg-card my-2 p-2 rounded-lg flex gap-1 items-start'
                  : '',
                activeEditIndex === index && isChunck ? 'bg-bg-title' : '',
              )}
            >
              {isChunck && !isReadonly && (
                <Checkbox
                  onCheckedChange={(e) => {
                    handleCheck(e, index);
                  }}
                  checked={selectedChunkIds?.some(
                    (id) => id.toString() === index.toString(),
                  )}
                ></Checkbox>
              )}
              {activeEditIndex === index && (
                <div
                  ref={editDivRef}
                  contentEditable={!isReadonly}
                  onBlur={handleSave}
                  className={cn(
                    'w-full bg-transparent text-text-secondary border-none focus-visible:border-none focus-visible:ring-0 focus-visible:ring-offset-0 focus-visible:outline-none p-0',

                    className,
                  )}
                ></div>
              )}
              {activeEditIndex !== index && (
                <div
                  className={cn(
                    'text-text-secondary overflow-auto scrollbar-auto w-full min-h-3',
                    {
                      [styles.contentEllipsis]:
                        textMode === ChunkTextMode.Ellipse,
                    },
                  )}
                  key={index}
                  onClick={(e) => {
                    clickChunk(item as unknown as IChunk);
                    console.log('clickChunk', item, index);
                    if (!isReadonly) {
                      handleEdit(e, index);
                    }
                  }}
                >
                  {item[parserKey]}
                </div>
              )}
            </section>
          );
        })}
    </>
  );
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataflow-result/components/parse-editer/json-parser.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): parserKeyMap, ArrayContainer
**Imports** (9): @/components/ui/checkbox, @/lib/utils, lodash, react, ../../constant, ../../index.less, ../../interface, ./hook, ./interface

## Detailed Component Breakdown

### Component/Function: `ArrayContainer`


## Dependencies & Imports

- `../../constant`
- `../../index.less`
- `../../interface`
- `./hook`
- `./interface`
- `@/components/ui/checkbox`
- `@/lib/utils`
- `lodash`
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

- Potential test files: `web/src/pages/dataflow-result/components/parse-editer/json-parser.tsx`, `web/src/pages/dataflow-result/components/parse-editer/json-parser.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [json-parser.tsx_kw.md](./json-parser.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.170986*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
