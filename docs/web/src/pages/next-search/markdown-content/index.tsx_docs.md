# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/next-search/markdown-content/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 9,318 bytes (9.10 KB)
- **Lines**: 299
- **Words**: 702
- **Characters**: 9,318
- **Last Modified**: 2025-11-19T02:13:24.792588
- **Extension**: `.tsx`

## Original Source

```tsx
import Image from '@/components/image';
import SvgIcon from '@/components/svg-icon';
import { IReference, IReferenceChunk } from '@/interfaces/database/chat';
import { getExtension } from '@/utils/document-util';
import { InfoCircleOutlined } from '@ant-design/icons';
import DOMPurify from 'dompurify';
import { memo, useCallback, useEffect, useMemo } from 'react';
import Markdown from 'react-markdown';
import reactStringReplace from 'react-string-replace';
import SyntaxHighlighter from 'react-syntax-highlighter';
import rehypeKatex from 'rehype-katex';
import rehypeRaw from 'rehype-raw';
import remarkGfm from 'remark-gfm';
import remarkMath from 'remark-math';
import { visitParents } from 'unist-util-visit-parents';

import { useFetchDocumentThumbnailsByIds } from '@/hooks/document-hooks';
import { useTranslation } from 'react-i18next';

import 'katex/dist/katex.min.css'; // `rehype-katex` does not import the CSS for you

import {
  preprocessLaTeX,
  replaceThinkToSection,
  showImage,
} from '@/utils/chat';

import { Button } from '@/components/ui/button';
import {
  Popover,
  PopoverContent,
  PopoverTrigger,
} from '@/components/ui/popover';
import { currentReg, replaceTextByOldReg } from '@/pages/next-chats/utils';
import classNames from 'classnames';
import { omit } from 'lodash';
import { pipe } from 'lodash/fp';

const getChunkIndex = (match: string) => Number(match);

// Defining Tailwind CSS class name constants
const styles = {
  referenceChunkImage: 'w-[10vw] object-contain',
  referenceInnerChunkImage: 'block object-contain max-w-full max-h-[6vh]',
  referenceImagePreview: 'max-w-[45vw] max-h-[45vh]',
  chunkContentText: 'max-h-[45vh] overflow-y-auto',
  documentLink: 'p-0',
  referenceIcon: 'px-[6px]',
  fileThumbnail: 'inline-block max-w-[40px]',
};

// TODO: The display of the table is inconsistent with the display previously placed in the MessageItem.
const MarkdownContent = ({
  reference,
  clickDocumentButton,
  content,
}: {
  content: string;
  loading: boolean;
  reference: IReference;
  clickDocumentButton?: (documentId: string, chunk: IReferenceChunk) => void;
}) => {
  const { t } = useTranslation();
  const { setDocumentIds, data: fileThumbnails } =
    useFetchDocumentThumbnailsByIds();
  const contentWithCursor = useMemo(() => {
    let text = DOMPurify.sanitize(content, {
      ADD_TAGS: ['think', 'section'],
      ADD_ATTR: ['class'],
    });
    // let text = content;
    if (text === '') {
      text = t('chat.searching');
    }
    const nextText = replaceTextByOldReg(text);
    return pipe(replaceThinkToSection, preprocessLaTeX)(nextText);
  }, [content, t]);

  useEffect(() => {
    const docAggs = reference?.doc_aggs;
    setDocumentIds(Array.isArray(docAggs) ? docAggs.map((x) => x.doc_id) : []);
  }, [reference, setDocumentIds]);

  const handleDocumentButtonClick = useCallback(
    (
      documentId: string,
      chunk: IReferenceChunk,
      // isPdf: boolean,
      // documentUrl?: string,
    ) =>
      () => {
        // if (!isPdf) {
        //   if (!documentUrl) {
        //     return;
        //   }
        //   window.open(documentUrl, '_blank');
        // } else {
        clickDocumentButton?.(documentId, chunk);
        // }
      },
    [clickDocumentButton],
  );

  const rehypeWrapReference = () => {
    return function wrapTextTransform(tree: any) {
      visitParents(tree, 'text', (node, ancestors) => {
        const latestAncestor = ancestors.at(-1);
        if (
          latestAncestor.tagName !== 'custom-typography' &&
          latestAncestor.tagName !== 'code'
        ) {
          node.type = 'element';
          node.tagName = 'custom-typography';
          node.properties = {};
          node.children = [{ type: 'text', value: node.value }];
        }
      });
    };
  };

  const getReferenceInfo = useCallback(
    (chunkIndex: number) => {
      const chunks = reference?.chunks ?? [];
      const chunkItem = chunks[chunkIndex];
      const document = reference?.doc_aggs?.find(
        (x) => x?.doc_id === chunkItem?.document_id,
      );
      const documentId = document?.doc_id;
      const documentUrl = document?.url;
      const fileThumbnail = documentId ? fileThumbnails[documentId] : '';
      const fileExtension = documentId ? getExtension(document?.doc_name) : '';
      const imageId = chunkItem?.image_id;

      return {
        documentUrl,
        fileThumbnail,
        fileExtension,
        imageId,
        chunkItem,
        documentId,
        document,
      };
    },
    [fileThumbnails, reference],
  );

  const getPopoverContent = useCallback(
    (chunkIndex: number) => {
      const {
        fileThumbnail,
        fileExtension,
        imageId,
        chunkItem,
        documentId,
        document,
      } = getReferenceInfo(chunkIndex);

      return (
        <div key={chunkItem?.id} className="flex gap-2">
          {imageId && (
            <Popover>
              <PopoverTrigger>
                <Image
                  id={imageId}
                  className={styles.referenceChunkImage}
                ></Image>
              </PopoverTrigger>
              <PopoverContent>
                <Image
                  id={imageId}
                  className={styles.referenceImagePreview}
                ></Image>
              </PopoverContent>
            </Popover>
          )}
          <div className={'space-y-2 max-w-[40vw]'}>
            <div
              dangerouslySetInnerHTML={{
                __html: DOMPurify.sanitize(chunkItem?.content ?? ''),
              }}
              className={classNames(styles.chunkContentText)}
            ></div>
            {documentId && (
              <div className="flex gap-2">
                {fileThumbnail ? (
                  <img
                    src={fileThumbnail}
                    alt=""
                    className={styles.fileThumbnail}
                  />
                ) : (
                  <SvgIcon
                    name={`file-icon/${fileExtension}`}
                    width={24}
                  ></SvgIcon>
                )}
                <Button
                  variant="link"
                  className={classNames(styles.documentLink, 'text-wrap')}
                  onClick={handleDocumentButtonClick(
                    documentId,
                    chunkItem,
                    // fileExtension === 'pdf',
                    // documentUrl,
                  )}
                >
                  {document?.doc_name}
                </Button>
              </div>
            )}
          </div>
        </div>
      );
    },
    [getReferenceInfo, handleDocumentButtonClick],
  );

  const renderReference = useCallback(
    (text: string) => {
      let replacedText = reactStringReplace(text, currentReg, (match, i) => {
        const chunkIndex = getChunkIndex(match);

        const { imageId, chunkItem, documentId } = getReferenceInfo(chunkIndex);

        const docType = chunkItem?.doc_type;

        return showImage(docType) ? (
          <Image
            id={imageId}
            className={styles.referenceInnerChunkImage}
            onClick={
              documentId
                ? handleDocumentButtonClick(
                    documentId,
                    chunkItem,
                    // fileExtension === 'pdf',
                    // documentUrl,
                  )
                : () => {}
            }
          ></Image>
        ) : (
          <Popover>
            <PopoverTrigger>
              <InfoCircleOutlined className={styles.referenceIcon} />
            </PopoverTrigger>
            <PopoverContent className="!w-fit">
              {getPopoverContent(chunkIndex)}
            </PopoverContent>
          </Popover>
        );
      });

      return replacedText;
    },
    [getPopoverContent, getReferenceInfo, handleDocumentButtonClick],
  );

  return (
    <Markdown
      rehypePlugins={[rehypeWrapReference, rehypeKatex, rehypeRaw]}
      remarkPlugins={[remarkGfm, remarkMath]}
      className="[&>section.think]:pl-[10px] [&>section.think]:text-[#8b8b8b] [&>section.think]:border-l-2 [&>section.think]:border-l-[#d5d3d3] [&>section.think]:mb-[10px] [&>section.think]:text-xs [&>blockquote]:pl-[10px] [&>blockquote]:border-l-4 [&>blockquote]:border-l-[#ccc] text-sm"
      components={
        {
          'custom-typography': ({ children }: { children: string }) =>
            renderReference(children),
          code(props: any) {
            const { children, className, ...rest } = props;
            const restProps = omit(rest, 'node');
            const match = /language-(\w+)/.exec(className || '');
            return match ? (
              <SyntaxHighlighter
                {...restProps}
                PreTag="div"
                language={match[1]}
                wrapLongLines
              >
                {String(children).replace(/\n$/, '')}
              </SyntaxHighlighter>
            ) : (
              <code
                {...restProps}
                className={classNames(className, 'text-wrap')}
              >
                {children}
              </code>
            );
          },
        } as any
      }
    >
      {contentWithCursor}
    </Markdown>
  );
};

export default memo(MarkdownContent);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/next-search/markdown-content/index.tsx`.

Contains 1 class(es) and approximately 4 function(s).

## Structure Analysis

**Exports** (1): memo
**Imports** (22): @/components/image, @/components/svg-icon, @/interfaces/database/chat, @/utils/document-util, @ant-design/icons, dompurify, react, react-markdown, react-string-replace, react-syntax-highlighter, rehype-katex, rehype-raw, remark-gfm, remark-math, unist-util-visit-parents, @/hooks/document-hooks, react-i18next, @/components/ui/button, @/pages/next-chats/utils, classnames

## Detailed Component Breakdown

### Component/Function: `MarkdownContent`


## Dependencies & Imports

- `@/components/image`
- `@/components/svg-icon`
- `@/components/ui/button`
- `@/hooks/document-hooks`
- `@/interfaces/database/chat`
- `@/pages/next-chats/utils`
- `@/utils/document-util`
- `@ant-design/icons`
- `classnames`
- `dompurify`
- `lodash/fp`
- `lodash`
- `react-i18next`
- `react-markdown`
- `react-string-replace`
- `react-syntax-highlighter`
- `react`
- `rehype-katex`
- `rehype-raw`
- `remark-gfm`
- `remark-math`
- `unist-util-visit-parents`

## Usage Examples

Usage examples would be extracted from:
- Inline code comments
- Test files
- Example sections in documentation
- README references

For specific usage, refer to test files and integration points.

## Performance & Security Considerations

⚠️ **Security**: Uses `eval()` or `exec()` - potential code injection risk.
📝 **Note**: Contains TODO/FIXME comments indicating pending work.

## Related Files

- Potential test files: `web/src/pages/next-search/markdown-content/index.tsx`, `web/src/pages/next-search/markdown-content/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

35 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.897949*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
