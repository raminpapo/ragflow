# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-testing/testing-control/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,496 bytes (3.41 KB)
- **Lines**: 110
- **Words**: 276
- **Characters**: 3,496
- **Last Modified**: 2025-11-19T02:13:24.549585
- **Extension**: `.tsx`

## Original Source

```tsx
import Rerank from '@/components/rerank';
import SimilaritySlider from '@/components/similarity-slider';
import { useTranslate } from '@/hooks/common-hooks';
import { useChunkIsTesting } from '@/hooks/knowledge-hooks';
import { Button, Card, Divider, Flex, Form, Input } from 'antd';
import { FormInstance } from 'antd/lib';
import { LabelWordCloud } from './label-word-cloud';

import { CrossLanguageItem } from '@/components/cross-language-item';
import { UseKnowledgeGraphItem } from '@/components/use-knowledge-graph-item';
import styles from './index.less';

type FieldType = {
  similarity_threshold?: number;
  vector_similarity_weight?: number;
  question: string;
};

interface IProps {
  form: FormInstance;
  handleTesting: (documentIds?: string[]) => Promise<any>;
  selectedDocumentIds: string[];
}

const TestingControl = ({
  form,
  handleTesting,
  selectedDocumentIds,
}: IProps) => {
  const question = Form.useWatch('question', { form, preserve: true });
  const loading = useChunkIsTesting();
  const { t } = useTranslate('knowledgeDetails');

  const buttonDisabled =
    !question || (typeof question === 'string' && question.trim() === '');

  const onClick = () => {
    handleTesting(selectedDocumentIds);
  };

  return (
    <section className={styles.testingControlWrapper}>
      <div>
        <b>{t('testing')}</b>
      </div>
      <p>{t('testingDescription')}</p>
      <Divider></Divider>
      <section>
        <Form name="testing" layout="vertical" form={form}>
          <SimilaritySlider isTooltipShown></SimilaritySlider>
          <Rerank></Rerank>
          <UseKnowledgeGraphItem filedName={['use_kg']}></UseKnowledgeGraphItem>
          <CrossLanguageItem name={'cross_languages'}></CrossLanguageItem>
          <Card size="small" title={t('testText')}>
            <Form.Item<FieldType>
              name={'question'}
              rules={[{ required: true, message: t('testTextPlaceholder') }]}
            >
              <Input.TextArea autoSize={{ minRows: 8 }}></Input.TextArea>
            </Form.Item>
            <Flex justify={'end'}>
              <Button
                type="primary"
                size="small"
                onClick={onClick}
                disabled={buttonDisabled}
                loading={loading}
              >
                {t('testingLabel')}
              </Button>
            </Flex>
          </Card>
        </Form>
      </section>
      <LabelWordCloud></LabelWordCloud>
      {/* <section>
        <div className={styles.historyTitle}>
          <Space size={'middle'}>
            <HistoryOutlined className={styles.historyIcon} />
            <b>Test history</b>
          </Space>
        </div>
        <Space
          direction="vertical"
          size={'middle'}
          className={styles.historyCardWrapper}
        >
          {list.map((x) => (
            <Card className={styles.historyCard} key={x}>
              <Flex justify={'space-between'} gap={'small'}>
                <span>{x}</span>
                <div className={styles.historyText}>
                  content dcjsjl snldsh svnodvn svnodrfn svjdoghdtbnhdo
                  sdvhodhbuid sldghdrlh
                </div>
                <Flex gap={'small'}>
                  <span>time</span>
                  <DeleteOutlined></DeleteOutlined>
                </Flex>
              </Flex>
            </Card>
          ))}
        </Space>
      </section> */}
    </section>
  );
};

export default TestingControl;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-testing/testing-control/index.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): TestingControl
**Imports** (10): @/components/rerank, @/components/similarity-slider, @/hooks/common-hooks, @/hooks/knowledge-hooks, antd, antd/lib, ./label-word-cloud, @/components/cross-language-item, @/components/use-knowledge-graph-item, ./index.less

## Detailed Component Breakdown

### Component/Function: `TestingControl`


## Dependencies & Imports

- `./index.less`
- `./label-word-cloud`
- `@/components/cross-language-item`
- `@/components/rerank`
- `@/components/similarity-slider`
- `@/components/use-knowledge-graph-item`
- `@/hooks/common-hooks`
- `@/hooks/knowledge-hooks`
- `antd/lib`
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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-testing/testing-control/index.tsx`, `web/src/pages/add-knowledge/components/knowledge-testing/testing-control/index.tsx`

## Testing

This appears to be a test file with approximately 0 test case(s).

## Keywords Extracted

14 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.500628*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
