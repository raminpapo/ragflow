# Documentation: variable-on-change-plugin.tsx

**Path**: `web/src/pages/agent/form/components/prompt-editor/variable-on-change-plugin.tsx`  
**Lines**: 38  
**Size**: 1277 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useLexicalComposerContext } from '@lexical/react/LexicalComposerContext';
import { EditorState, LexicalEditor } from 'lexical';
import { useEffect } from 'react';
import { ProgrammaticTag } from './constant';

interface VariableOnChangePluginProps {
  onChange: (
    editorState: EditorState,
    editor?: LexicalEditor,
    tags?: Set<string>,
  ) => void;
}

export function VariableOnChangePlugin({
  onChange,
}: VariableOnChangePluginProps) {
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

## Overview

**Imports** (4 total):
```typescript
import { useLexicalComposerContext } from '@lexical/react/LexicalComposerContext';
import { EditorState, LexicalEditor } from 'lexical';
import { useEffect } from 'react';
import { ProgrammaticTag } from './constant';
```

**Interfaces** (1): VariableOnChangePluginProps

**Functions/Constants** (3): VariableOnChangePlugin, that, isProgrammaticUpdate


## Detailed Component Walkthrough

### `VariableOnChangePlugin`
**Type**: Function/Component
**Parameters**: `{
  onChange,
}: VariableOnChangePluginProps`


## Dependencies and Relationships

**External Dependencies** (3): @lexical/react/LexicalComposerContext, lexical, react
**Relative Imports** (1): ./constant

**Related Files in `web/src/pages/agent/form/components/prompt-editor/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_variable-on-change-plugin.tsx`, `variable-on-change-plugin_test.tsx`