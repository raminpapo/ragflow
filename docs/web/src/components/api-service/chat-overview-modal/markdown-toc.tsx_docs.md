# File Documentation: markdown-toc.tsx

## File Metadata
- **Path**: `web/src/components/api-service/chat-overview-modal/markdown-toc.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,896 bytes (1.85 KB)
- **Lines**: 75
- **Words**: 158
- **Characters**: 1,896
- **Last Modified**: 2025-11-19T02:13:24.393584
- **Extension**: `.tsx`

## Original Source

```tsx
import { Anchor } from 'antd';
import type { AnchorLinkItemProps } from 'antd/es/anchor/Anchor';
import React, { useEffect, useState } from 'react';

interface MarkdownTocProps {
  content: string;
}

const MarkdownToc: React.FC<MarkdownTocProps> = ({ content }) => {
  const [items, setItems] = useState<AnchorLinkItemProps[]>([]);

  useEffect(() => {
    const generateTocItems = () => {
      const headings = document.querySelectorAll(
        '.wmde-markdown h2, .wmde-markdown h3',
      );
      const tocItems: AnchorLinkItemProps[] = [];
      let currentH2Item: AnchorLinkItemProps | null = null;

      headings.forEach((heading) => {
        const title = heading.textContent || '';
        const id = heading.id;
        const isH2 = heading.tagName.toLowerCase() === 'h2';

        if (id && title) {
          const item: AnchorLinkItemProps = {
            key: id,
            href: `#${id}`,
            title,
          };

          if (isH2) {
            currentH2Item = item;
            tocItems.push(item);
          } else {
            if (currentH2Item) {
              if (!currentH2Item.children) {
                currentH2Item.children = [];
              }
              currentH2Item.children.push(item);
            } else {
              tocItems.push(item);
            }
          }
        }
      });

      setItems(tocItems.slice(1));
    };

    setTimeout(generateTocItems, 100);
  }, [content]);

  return (
    <div
      className="markdown-toc bg-bg-base text-text-primary shadow shadow-text-secondary"
      style={{
        position: 'fixed',
        right: 20,
        top: 100,
        bottom: 150,
        width: 200,
        padding: '10px',
        maxHeight: 'calc(100vh - 170px)',
        overflowY: 'auto',
        zIndex: 1000,
      }}
    >
      <Anchor items={items} affix={false} />
    </div>
  );
};

export default MarkdownToc;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/api-service/chat-overview-modal/markdown-toc.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): MarkdownToc
**Imports** (3): antd, antd/es/anchor/Anchor, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `antd/es/anchor/Anchor`
- `antd`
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

- Potential test files: `web/src/components/api-service/chat-overview-modal/markdown-toc.tsx`, `web/src/components/api-service/chat-overview-modal/markdown-toc.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [markdown-toc.tsx_kw.md](./markdown-toc.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.889640*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
