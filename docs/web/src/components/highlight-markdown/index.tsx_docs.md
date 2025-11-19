# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/components/highlight-markdown/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,718 bytes (1.68 KB)
- **Lines**: 60
- **Words**: 151
- **Characters**: 1,718
- **Last Modified**: 2025-11-19T02:13:24.412584
- **Extension**: `.tsx`

## Original Source

```tsx
import classNames from 'classnames';
import Markdown from 'react-markdown';
import { Prism as SyntaxHighlighter } from 'react-syntax-highlighter';
import {
  oneDark,
  oneLight,
} from 'react-syntax-highlighter/dist/esm/styles/prism';
import rehypeKatex from 'rehype-katex';
import rehypeRaw from 'rehype-raw';
import remarkGfm from 'remark-gfm';
import remarkMath from 'remark-math';

import 'katex/dist/katex.min.css'; // `rehype-katex` does not import the CSS for you

import { preprocessLaTeX } from '@/utils/chat';
import { useIsDarkTheme } from '../theme-provider';
import styles from './index.less';

const HightLightMarkdown = ({
  children,
}: {
  children: string | null | undefined;
}) => {
  const isDarkTheme = useIsDarkTheme();

  return (
    <Markdown
      remarkPlugins={[remarkGfm, remarkMath]}
      rehypePlugins={[rehypeRaw, rehypeKatex]}
      className={classNames(styles.text)}
      components={
        {
          code(props: any) {
            const { children, className, ...rest } = props;
            const match = /language-(\w+)/.exec(className || '');
            return match ? (
              <SyntaxHighlighter
                {...rest}
                PreTag="div"
                language={match[1]}
                style={isDarkTheme ? oneDark : oneLight}
              >
                {String(children).replace(/\n$/, '')}
              </SyntaxHighlighter>
            ) : (
              <code {...rest} className={`${className} ${styles.code}`}>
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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/highlight-markdown/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): HightLightMarkdown
**Imports** (10): classnames, react-markdown, react-syntax-highlighter, rehype-katex, rehype-raw, remark-gfm, remark-math, @/utils/chat, ../theme-provider, ./index.less

## Detailed Component Breakdown

### Component/Function: `HightLightMarkdown`


## Dependencies & Imports

- `../theme-provider`
- `./index.less`
- `@/utils/chat`
- `classnames`
- `react-markdown`
- `react-syntax-highlighter`
- `rehype-katex`
- `rehype-raw`
- `remark-gfm`
- `remark-math`

## Usage Examples

Usage examples would be extracted from:
- Inline code comments
- Test files
- Example sections in documentation
- README references

For specific usage, refer to test files and integration points.

## Performance & Security Considerations

⚠️ **Security**: Uses `eval()` or `exec()` - potential code injection risk.

## Related Files

- Potential test files: `web/src/components/highlight-markdown/index.tsx`, `web/src/components/highlight-markdown/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.061989*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
