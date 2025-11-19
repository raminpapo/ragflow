# Documentation: api-content.tsx

**Path**: `web/src/components/api-service/chat-overview-modal/api-content.tsx`  
**Lines**: 72  
**Size**: 2180 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (9 total):
```typescript
import { useSetModalState, useTranslate } from '@/hooks/common-hooks';
import { LangfuseCard } from '@/pages/user-setting/setting-model/langfuse';
import apiDoc from '@parent/docs/references/http_api_reference.md';
import MarkdownPreview from '@uiw/react-markdown-preview';
import { Button, Card, Flex, Space } from 'antd';
import ChatApiKeyModal from '../chat-api-key-modal';
import { usePreviewChat } from '../hooks';
import BackendServiceApi from './backend-service-api';
import MarkdownToc from './markdown-toc';
```

**Functions/Constants** (1): ApiContent


## Detailed Component Walkthrough

### `ApiContent`
**Type**: Function/Component
**Parameters**: `{
  id,
  idKey,
  hideChatPreviewCard = false,
}: {
  id?: string;
  idKey: string;
  hideChatPreviewCard?: boolean;
}`


## Dependencies and Relationships

**External Dependencies** (5): @/hooks/common-hooks, @/pages/user-setting/setting-model/langfuse, @parent/docs/references/http_api_reference.md, @uiw/react-markdown-preview, antd
**Relative Imports** (4): ../chat-api-key-modal, ../hooks, ./backend-service-api, ./markdown-toc

**Related Files in `web/src/components/api-service/chat-overview-modal/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_api-content.tsx`, `api-content_test.tsx`