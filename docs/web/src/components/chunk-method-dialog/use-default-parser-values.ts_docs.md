# Documentation: use-default-parser-values.ts

**Path**: `web/src/components/chunk-method-dialog/use-default-parser-values.ts`  
**Lines**: 62  
**Size**: 1616 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { IParserConfig } from '@/interfaces/database/document';
import { useCallback, useMemo } from 'react';
import { useTranslation } from 'react-i18next';
import { ParseDocumentType } from '../layout-recognize-form-field';

export function useDefaultParserValues() {
  const { t } = useTranslation();

  const defaultParserValues = useMemo(() => {
    const defaultParserValues = {
      task_page_size: 12,
      layout_recognize: ParseDocumentType.DeepDOC,
      chunk_token_num: 512,
      delimiter: '\n',
      auto_keywords: 0,
      auto_questions: 0,
      html4excel: false,
      toc_extraction: false,
      // raptor: {
      //   use_raptor: false,
      //   prompt: t('knowledgeConfiguration.promptText'),
      //   max_token: 256,
      //   threshold: 0.1,
      //   max_cluster: 64,
      //   random_seed: 0,
      // },
      // graphrag: {
      //   use_graphrag: false,
      // },
      entity_types: [],
      pages: [],
    };

    return defaultParserValues;
  }, [t]);

  return defaultParserValues;
}

export function useFillDefaultValueOnMount() {
  const defaultParserValues = useDefaultParserValues();

  const fillDefaultValue = useCallback(
    (parserConfig: IParserConfig) => {
      return Object.entries(defaultParserValues).reduce<Record<string, any>>(
        (pre, [key, value]) => {
          if (key in parserConfig) {
            pre[key] = parserConfig[key as keyof IParserConfig];
          } else {
            pre[key] = value;
          }
          return pre;
        },
        {},
      );
    },
    [defaultParserValues],
  );

  return fillDefaultValue;
}

```

## Overview

**Imports** (4 total):
```typescript
import { IParserConfig } from '@/interfaces/database/document';
import { useCallback, useMemo } from 'react';
import { useTranslation } from 'react-i18next';
import { ParseDocumentType } from '../layout-recognize-form-field';
```

**Functions/Constants** (6): useDefaultParserValues, defaultParserValues, defaultParserValues, useFillDefaultValueOnMount, defaultParserValues, fillDefaultValue


## Detailed Component Walkthrough

### `useDefaultParserValues`
**Type**: Function/Component

### `useFillDefaultValueOnMount`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (3): @/interfaces/database/document, react, react-i18next
**Relative Imports** (1): ../layout-recognize-form-field

**Related Files in `web/src/components/chunk-method-dialog/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-default-parser-values.ts`, `use-default-parser-values_test.ts`