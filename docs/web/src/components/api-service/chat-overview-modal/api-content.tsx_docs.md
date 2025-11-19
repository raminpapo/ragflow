# File Documentation: api-content.tsx

## File Metadata
- **Path**: `web/src/components/api-service/chat-overview-modal/api-content.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,180 bytes (2.13 KB)
- **Lines**: 72
- **Words**: 174
- **Characters**: 2,180
- **Last Modified**: 2025-11-19T02:13:24.392584
- **Extension**: `.tsx`

## Original Source

```tsx
import { useSetModalState, useTranslate } from '@/hooks/common-hooks';
import { LangfuseCard } from '@/pages/user-setting/setting-model/langfuse';
import apiDoc from '@parent/docs/references/http_api_reference.md';
import MarkdownPreview from '@uiw/react-markdown-preview';
import { Button, Card, Flex, Space } from 'antd';
import ChatApiKeyModal from '../chat-api-key-modal';
import { usePreviewChat } from '../hooks';
import BackendServiceApi from './backend-service-api';
import MarkdownToc from './markdown-toc';

const ApiContent = ({
  id,
  idKey,
  hideChatPreviewCard = false,
}: {
  id?: string;
  idKey: string;
  hideChatPreviewCard?: boolean;
}) => {
  const { t } = useTranslate('chat');
  const {
    visible: apiKeyVisible,
    hideModal: hideApiKeyModal,
    showModal: showApiKeyModal,
  } = useSetModalState();
  // const { embedVisible, hideEmbedModal, showEmbedModal, embedToken } =
  //   useShowEmbedModal(idKey);

  const { handlePreview } = usePreviewChat(idKey);

  return (
    <div className="pb-2">
      <Flex vertical gap={'middle'}>
        <BackendServiceApi show={showApiKeyModal}></BackendServiceApi>
        {!hideChatPreviewCard && (
          <Card title={`${name} Web App`}>
            <Flex gap={8} vertical>
              <Space size={'middle'}>
                <Button onClick={handlePreview}>{t('preview')}</Button>
                {/* <Button onClick={() => showEmbedModal(id)}>
                  {t('embedded')}
                </Button> */}
              </Space>
            </Flex>
          </Card>
        )}
        <div style={{ position: 'relative' }}>
          <MarkdownToc content={apiDoc} />
        </div>
        <MarkdownPreview source={apiDoc}></MarkdownPreview>
      </Flex>
      {apiKeyVisible && (
        <ChatApiKeyModal
          hideModal={hideApiKeyModal}
          dialogId={id}
          idKey={idKey}
        ></ChatApiKeyModal>
      )}
      {/* {embedVisible && (
        <EmbedModal
          token={embedToken}
          visible={embedVisible}
          hideModal={hideEmbedModal}
        ></EmbedModal>
      )} */}
      <LangfuseCard></LangfuseCard>
    </div>
  );
};

export default ApiContent;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/api-service/chat-overview-modal/api-content.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ApiContent
**Imports** (9): @/hooks/common-hooks, @/pages/user-setting/setting-model/langfuse, @parent/docs/references/http_api_reference.md, @uiw/react-markdown-preview, antd, ../chat-api-key-modal, ../hooks, ./backend-service-api, ./markdown-toc

## Detailed Component Breakdown

### Component/Function: `ApiContent`


## Dependencies & Imports

- `../chat-api-key-modal`
- `../hooks`
- `./backend-service-api`
- `./markdown-toc`
- `@/hooks/common-hooks`
- `@/pages/user-setting/setting-model/langfuse`
- `@parent/docs/references/http_api_reference.md`
- `@uiw/react-markdown-preview`
- `antd`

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

- Potential test files: `web/src/components/api-service/chat-overview-modal/api-content.tsx`, `web/src/components/api-service/chat-overview-modal/api-content.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [api-content.tsx_kw.md](./api-content.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.877775*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
