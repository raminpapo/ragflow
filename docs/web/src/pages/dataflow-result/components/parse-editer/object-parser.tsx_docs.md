# File Documentation: object-parser.tsx

## File Metadata
- **Path**: `web/src/pages/dataflow-result/components/parse-editer/object-parser.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,570 bytes (2.51 KB)
- **Lines**: 97
- **Words**: 205
- **Characters**: 2,570
- **Last Modified**: 2025-11-19T02:13:24.722587
- **Extension**: `.tsx`

## Original Source

```tsx
import { cn } from '@/lib/utils';
import { useCallback, useEffect } from 'react';
import { ChunkTextMode } from '../../constant';
import styles from '../../index.less';
import { IChunk } from '../../interface';
import { useParserInit } from './hook';
import { IObjContainerProps } from './interface';
export const ObjectContainer = (props: IObjContainerProps) => {
  const {
    initialValue,
    isChunck,
    onSave,
    className,
    textMode,
    clickChunk,
    isReadonly,
  } = props;

  const {
    content,
    // setContent,
    activeEditIndex,
    setActiveEditIndex,
    editDivRef,
  } = useParserInit({ initialValue });

  const handleEdit = useCallback(() => {
    // setContent((pre) => ({
    //   ...pre,
    //   value: escapeNewlines(e.target.innerText),
    // }));
    setActiveEditIndex(1);
  }, [setActiveEditIndex]);

  const handleSave = useCallback(
    (e: any) => {
      const saveData = {
        ...content,
        value: e.target.textContent,
      };
      onSave(saveData);
      setActiveEditIndex(undefined);
    },
    [content, onSave, setActiveEditIndex],
  );

  useEffect(() => {
    if (activeEditIndex !== undefined && editDivRef.current) {
      editDivRef.current.focus();
      editDivRef.current.textContent = content.value as string;
      editDivRef.current.style.whiteSpace = 'pre-wrap';
    }
  }, [activeEditIndex, content, editDivRef]);

  return (
    <>
      <section
        className={
          isChunck
            ? 'bg-bg-card my-2 p-2 rounded-lg flex gap-1 items-start'
            : ''
        }
      >
        {activeEditIndex && (
          <div
            ref={editDivRef}
            contentEditable={!isReadonly}
            onBlur={handleSave}
            className={cn(
              'w-full bg-transparent text-text-secondary border-none focus-visible:border-none focus-visible:ring-0 focus-visible:ring-offset-0 focus-visible:outline-none p-0',
              className,
            )}
          />
        )}
        {!activeEditIndex && (
          <div
            className={cn(
              'text-text-secondary overflow-auto scrollbar-auto whitespace-pre-wrap w-full',
              {
                [styles.contentEllipsis]: textMode === ChunkTextMode.Ellipse,
              },
            )}
            onClick={() => {
              clickChunk(content as unknown as IChunk);
              if (!isReadonly) {
                handleEdit();
              }
            }}
          >
            {content.value as string}
          </div>
        )}
      </section>
    </>
  );
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataflow-result/components/parse-editer/object-parser.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ObjectContainer
**Imports** (7): @/lib/utils, react, ../../constant, ../../index.less, ../../interface, ./hook, ./interface

## Detailed Component Breakdown

### Component/Function: `ObjectContainer`


## Dependencies & Imports

- `../../constant`
- `../../index.less`
- `../../interface`
- `./hook`
- `./interface`
- `@/lib/utils`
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

- Potential test files: `web/src/pages/dataflow-result/components/parse-editer/object-parser.tsx`, `web/src/pages/dataflow-result/components/parse-editer/object-parser.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [object-parser.tsx_kw.md](./object-parser.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.175158*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
