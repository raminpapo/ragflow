# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/dataflow-result/components/parse-editer/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,890 bytes (1.85 KB)
- **Lines**: 67
- **Words**: 136
- **Characters**: 1,890
- **Last Modified**: 2025-11-19T02:13:24.722587
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataflow-result/components/parse-editer/index.tsx`.

Contains 0 class(es) and approximately 4 function(s).

## Structure Analysis

**Exports** (1): FormatPreserveEditor
**Imports** (4): @radix-ui/react-checkbox, ./interface, ./json-parser, ./object-parser

## Detailed Component Breakdown

### Component/Function: `FormatPreserveEditor`


## Dependencies & Imports

- `./interface`
- `./json-parser`
- `./object-parser`
- `@radix-ui/react-checkbox`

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

- Potential test files: `web/src/pages/dataflow-result/components/parse-editer/index.tsx`, `web/src/pages/dataflow-result/components/parse-editer/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.161778*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
