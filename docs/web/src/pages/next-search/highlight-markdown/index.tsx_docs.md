# Documentation: index.tsx

**Path**: `web/src/pages/next-search/highlight-markdown/index.tsx`  
**Lines**: 49  
**Size**: 1455 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import Markdown from 'react-markdown';
import { Prism as SyntaxHighlighter } from 'react-syntax-highlighter';
import rehypeKatex from 'rehype-katex';
import rehypeRaw from 'rehype-raw';
import remarkGfm from 'remark-gfm';
import remarkMath from 'remark-math';

import 'katex/dist/katex.min.css'; // `rehype-katex` does not import the CSS for you

import { preprocessLaTeX } from '@/utils/chat';

const HightLightMarkdown = ({
  children,
}: {
  children: string | null | undefined;
}) => {
  return (
    <Markdown
      remarkPlugins={[remarkGfm, remarkMath]}
      rehypePlugins={[rehypeRaw, rehypeKatex]}
      className="text-text-primary text-sm"
      components={
        {
          code(props: any) {
            const { children, className, ...rest } = props;
            const match = /language-(\w+)/.exec(className || '');
            return match ? (
              <SyntaxHighlighter {...rest} PreTag="div" language={match[1]}>
                {String(children).replace(/\n$/, '')}
              </SyntaxHighlighter>
            ) : (
              <code
                {...rest}
                className={`${className} pt-1 px-2 pb-2 m-0 whitespace-break-spaces rounded text-text-primary text-sm`}
              >
                {children}
              </code>
            );
          },
        } as any
      }
    >
      {children ? preprocessLaTeX(children) : children}
    </Markdown>
  );
};

export default HightLightMarkdown;

```

## Overview

**Imports** (8 total):
```typescript
import Markdown from 'react-markdown';
import { Prism as SyntaxHighlighter } from 'react-syntax-highlighter';
import rehypeKatex from 'rehype-katex';
import rehypeRaw from 'rehype-raw';
import remarkGfm from 'remark-gfm';
import remarkMath from 'remark-math';
import 'katex/dist/katex.min.css'; // `rehype-katex` does not import the CSS for you
import { preprocessLaTeX } from '@/utils/chat';
```

**Functions/Constants** (2): HightLightMarkdown, match


## Detailed Component Walkthrough

### `HightLightMarkdown`
**Type**: Function/Component
**Parameters**: `{
  children,
}: {
  children: string | null | undefined;
}`


## Dependencies and Relationships

**External Dependencies** (7): react-markdown, react-syntax-highlighter, rehype-katex, rehype-raw, remark-gfm, remark-math, @/utils/chat

**Related Files in `web/src/pages/next-search/highlight-markdown/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

⚠️ **Code Execution Risk**: `eval()` or `exec()` detected. Ensure input validation.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`