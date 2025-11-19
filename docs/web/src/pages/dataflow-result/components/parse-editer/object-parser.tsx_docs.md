# Documentation: object-parser.tsx

**Path**: `web/src/pages/dataflow-result/components/parse-editer/object-parser.tsx`  
**Lines**: 97  
**Size**: 2570 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (7 total):
```typescript
import { cn } from '@/lib/utils';
import { useCallback, useEffect } from 'react';
import { ChunkTextMode } from '../../constant';
import styles from '../../index.less';
import { IChunk } from '../../interface';
import { useParserInit } from './hook';
import { IObjContainerProps } from './interface';
```

**Functions/Constants** (4): ObjectContainer, handleEdit, handleSave, saveData


## Detailed Component Walkthrough

### `ObjectContainer`
**Type**: Function/Component
**Parameters**: `props: IObjContainerProps`


## Dependencies and Relationships

**External Dependencies** (2): @/lib/utils, react
**Relative Imports** (5): ../../constant, ../../index.less, ../../interface, ./hook, ./interface

**Related Files in `web/src/pages/dataflow-result/components/parse-editer/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_object-parser.tsx`, `object-parser_test.tsx`