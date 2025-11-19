# File Documentation: paste-handler-plugin.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/components/prompt-editor/paste-handler-plugin.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,379 bytes (2.32 KB)
- **Lines**: 84
- **Words**: 187
- **Characters**: 2,379
- **Last Modified**: 2025-11-19T02:13:24.603586
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/components/prompt-editor/paste-handler-plugin.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Imports** (2): @lexical/react/LexicalComposerContext, react

## Detailed Component Breakdown

### Component/Function: `PasteHandlerPlugin`


## Dependencies & Imports

- `@lexical/react/LexicalComposerContext`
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

- Potential test files: `web/src/pages/agent/form/components/prompt-editor/paste-handler-plugin.tsx`, `web/src/pages/agent/form/components/prompt-editor/paste-handler-plugin.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [paste-handler-plugin.tsx_kw.md](./paste-handler-plugin.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.043923*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
