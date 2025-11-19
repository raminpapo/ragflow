# Documentation: index.tsx

**Path**: `web/src/pages/dataflow-result/components/parse-editer/index.tsx`  
**Lines**: 67  
**Size**: 1890 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { CheckedState } from '@radix-ui/react-checkbox';
import { FormatPreserveEditorProps } from './interface';
import { ArrayContainer } from './json-parser';
import { ObjectContainer } from './object-parser';

const FormatPreserveEditor = ({
  initialValue,
  onSave,
  className,
  isChunck,
  handleCheckboxClick,
  selectedChunkIds,
  textMode,
  clickChunk,
  isReadonly,
}: FormatPreserveEditorProps) => {
  console.log('initialValue', initialValue);

  const escapeNewlines = (text: string) => {
    return text.replace(/\n/g, '\\n');
  };
  const unescapeNewlines = (text: string) => {
    return text.replace(/\\n/g, '\n');
  };
  const handleCheck = (e: CheckedState, id: string | number) => {
    handleCheckboxClick?.(id, e === 'indeterminate' ? false : e);
  };

  return (
    <div className="editor-container">
      {['json', 'chunks'].includes(initialValue.key) && (
        <ArrayContainer
          isReadonly={isReadonly}
          className={className}
          initialValue={initialValue}
          handleCheck={handleCheck}
          selectedChunkIds={selectedChunkIds}
          onSave={onSave}
          escapeNewlines={escapeNewlines}
          unescapeNewlines={unescapeNewlines}
          textMode={textMode}
          isChunck={isChunck}
          clickChunk={clickChunk}
        />
      )}

      {['text', 'html', 'markdown'].includes(initialValue.key) && (
        <ObjectContainer
          isReadonly={isReadonly}
          className={className}
          initialValue={initialValue}
          handleCheck={handleCheck}
          selectedChunkIds={selectedChunkIds}
          onSave={onSave}
          escapeNewlines={escapeNewlines}
          unescapeNewlines={unescapeNewlines}
          textMode={textMode}
          isChunck={isChunck}
          clickChunk={clickChunk}
        />
      )}
    </div>
  );
};

export default FormatPreserveEditor;

```

## Overview

**Imports** (4 total):
```typescript
import { CheckedState } from '@radix-ui/react-checkbox';
import { FormatPreserveEditorProps } from './interface';
import { ArrayContainer } from './json-parser';
import { ObjectContainer } from './object-parser';
```

**Functions/Constants** (4): FormatPreserveEditor, escapeNewlines, unescapeNewlines, handleCheck


## Detailed Component Walkthrough

### `FormatPreserveEditor`
**Type**: Function/Component
**Parameters**: `{
  initialValue,
  onSave,
  className,
  isChunck,
  handleCheckboxClick,
  selectedChunkIds,
  textMode,
  clickChunk,
  isReadonly,
}: FormatPreserveEditorProps`

### `escapeNewlines`
**Type**: Function/Component
**Parameters**: `text: string`

### `unescapeNewlines`
**Type**: Function/Component
**Parameters**: `text: string`

### `handleCheck`
**Type**: Function/Component
**Parameters**: `e: CheckedState, id: string | number`


## Dependencies and Relationships

**External Dependencies** (1): @radix-ui/react-checkbox
**Relative Imports** (3): ./interface, ./json-parser, ./object-parser

**Related Files in `web/src/pages/dataflow-result/components/parse-editer/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`