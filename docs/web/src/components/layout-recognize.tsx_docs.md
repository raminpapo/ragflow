# File Documentation: layout-recognize.tsx

## File Metadata
- **Path**: `web/src/components/layout-recognize.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,554 bytes (1.52 KB)
- **Lines**: 56
- **Words**: 136
- **Characters**: 1,554
- **Last Modified**: 2025-11-19T02:13:24.432584
- **Extension**: `.tsx`

## Original Source

```tsx
import { LlmModelType } from '@/constants/knowledge';
import { useTranslate } from '@/hooks/common-hooks';
import { useSelectLlmOptionsByModelType } from '@/hooks/llm-hooks';
import { Form, Select } from 'antd';
import { camelCase } from 'lodash';
import { useMemo } from 'react';

const enum DocumentType {
  DeepDOC = 'DeepDOC',
  PlainText = 'Plain Text',
}

const LayoutRecognize = () => {
  const { t } = useTranslate('knowledgeDetails');
  const allOptions = useSelectLlmOptionsByModelType();

  const options = useMemo(() => {
    const list = [DocumentType.DeepDOC, DocumentType.PlainText].map((x) => ({
      label: x === DocumentType.PlainText ? t(camelCase(x)) : 'DeepDoc',
      value: x,
    }));

    const image2TextList = allOptions[LlmModelType.Image2text].map((x) => {
      return {
        ...x,
        options: x.options.map((y) => {
          return {
            ...y,
            label: (
              <div className="flex justify-between items-center gap-2">
                {y.label}
                <span className="text-red-500 text-sm">Experimental</span>
              </div>
            ),
          };
        }),
      };
    });

    return [...list, ...image2TextList];
  }, [allOptions, t]);

  return (
    <Form.Item
      name={['parser_config', 'layout_recognize']}
      label={t('layoutRecognize')}
      initialValue={DocumentType.DeepDOC}
      tooltip={t('layoutRecognizeTip')}
    >
      <Select options={options} popupMatchSelectWidth={false} />
    </Form.Item>
  );
};

export default LayoutRecognize;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/layout-recognize.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): LayoutRecognize
**Imports** (6): @/constants/knowledge, @/hooks/common-hooks, @/hooks/llm-hooks, antd, lodash, react

## Detailed Component Breakdown

### Component/Function: `LayoutRecognize`


## Dependencies & Imports

- `@/constants/knowledge`
- `@/hooks/common-hooks`
- `@/hooks/llm-hooks`
- `antd`
- `lodash`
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

- Potential test files: `web/src/components/layout-recognize.tsx`, `web/src/components/layout-recognize.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [layout-recognize.tsx_kw.md](./layout-recognize.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.226421*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
