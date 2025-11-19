# Documentation: paste-handler-plugin.tsx

**Path**: `web/src/pages/agent/form/components/prompt-editor/paste-handler-plugin.tsx`  
**Lines**: 84  
**Size**: 2379 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useLexicalComposerContext } from '@lexical/react/LexicalComposerContext';
import {
  $createParagraphNode,
  $createTextNode,
  $getSelection,
  $isRangeSelection,
  PASTE_COMMAND,
} from 'lexical';
import { useEffect } from 'react';

function PasteHandlerPlugin() {
  const [editor] = useLexicalComposerContext();
  useEffect(() => {
    const removeListener = editor.registerCommand(
      PASTE_COMMAND,
      (clipboardEvent: ClipboardEvent) => {
        const clipboardData = clipboardEvent.clipboardData;
        if (!clipboardData) {
          return false;
        }

        const text = clipboardData.getData('text/plain');
        if (!text) {
          return false;
        }

        // Check if text contains line breaks
        if (text.includes('\n')) {
          editor.update(() => {
            const selection = $getSelection();
            if (selection && $isRangeSelection(selection)) {
              // Normalize line breaks, merge multiple consecutive line breaks into a single line break
              const normalizedText = text.replace(/\n{2,}/g, '\n');

              // Clear current selection
              selection.removeText();

              // Create a paragraph node to contain all content
              const paragraph = $createParagraphNode();

              // Split text by line breaks
              const lines = normalizedText.split('\n');

              // Process each line
              lines.forEach((lineText, index) => {
                // Add line text (if any)
                if (lineText) {
                  const textNode = $createTextNode(lineText);
                  paragraph.append(textNode);
                }

                // If not the last line, add a line break
                if (index < lines.length - 1) {
                  const lineBreak = $createTextNode('\n');
                  paragraph.append(lineBreak);
                }
              });

              // Insert paragraph
              selection.insertNodes([paragraph]);
            }
          });

          // Prevent default paste behavior
          clipboardEvent.preventDefault();
          return true;
        }

        // If no line breaks, use default behavior
        return false;
      },
      4,
    );

    return () => {
      removeListener();
    };
  }, [editor]);

  return null;
}

export { PasteHandlerPlugin };

```

## Overview

**Imports** (3 total):
```typescript
import { useLexicalComposerContext } from '@lexical/react/LexicalComposerContext';
import {
import { useEffect } from 'react';
```

**Functions/Constants** (10): PasteHandlerPlugin, removeListener, clipboardData, text, selection, normalizedText, paragraph, lines, textNode, lineBreak


## Detailed Component Walkthrough

### `PasteHandlerPlugin`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): @lexical/react/LexicalComposerContext, react

**Related Files in `web/src/pages/agent/form/components/prompt-editor/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_paste-handler-plugin.tsx`, `paste-handler-plugin_test.tsx`