# File Documentation: variable-on-change-plugin.tsx

## File Metadata
- **Path**: `web/src/components/prompt-editor/variable-on-change-plugin.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,232 bytes (1.20 KB)
- **Lines**: 36
- **Words**: 120
- **Characters**: 1,232
- **Last Modified**: 2025-11-19T02:13:24.458584
- **Extension**: `.tsx`

## Original Source

```tsx
import { useLexicalComposerContext } from '@lexical/react/LexicalComposerContext';
import { EditorState, LexicalEditor } from 'lexical';
import { useEffect } from 'react';
import { ProgrammaticTag } from './constant';

interface IProps {
  onChange: (
    editorState: EditorState,
    editor?: LexicalEditor,
    tags?: Set<string>,
  ) => void;
}

export function VariableOnChangePlugin({ onChange }: IProps) {
  // Access the editor through the LexicalComposerContext
  const [editor] = useLexicalComposerContext();
  // Wrap our listener in useEffect to handle the teardown and avoid stale references.
  useEffect(() => {
    // most listeners return a teardown function that can be called to clean them up.
    return editor.registerUpdateListener(
      ({ editorState, tags, dirtyElements }) => {
        // Check if there is a "programmatic" tag
        const isProgrammaticUpdate = tags.has(ProgrammaticTag);

        // The onchange event is only triggered when the data is manually updated
        // Otherwise, the content will be displayed incorrectly.
        if (dirtyElements.size > 0 && !isProgrammaticUpdate) {
          onChange(editorState);
        }
      },
    );
  }, [editor, onChange]);

  return null;
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/prompt-editor/variable-on-change-plugin.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): VariableOnChangePlugin
**Imports** (4): @lexical/react/LexicalComposerContext, lexical, react, ./constant

## Detailed Component Breakdown

### Component/Function: `VariableOnChangePlugin`


## Dependencies & Imports

- `./constant`
- `@lexical/react/LexicalComposerContext`
- `lexical`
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

- Potential test files: `web/src/components/prompt-editor/variable-on-change-plugin.tsx`, `web/src/components/prompt-editor/variable-on-change-plugin.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [variable-on-change-plugin.tsx_kw.md](./variable-on-change-plugin.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.457344*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
