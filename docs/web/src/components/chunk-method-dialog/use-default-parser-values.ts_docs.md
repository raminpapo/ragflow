# File Documentation: use-default-parser-values.ts

## File Metadata
- **Path**: `web/src/components/chunk-method-dialog/use-default-parser-values.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,616 bytes (1.58 KB)
- **Lines**: 62
- **Words**: 119
- **Characters**: 1,616
- **Last Modified**: 2025-11-19T02:13:24.399584
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/components/chunk-method-dialog/use-default-parser-values.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): useDefaultParserValues, useFillDefaultValueOnMount
**Imports** (4): @/interfaces/database/document, react, react-i18next, ../layout-recognize-form-field

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../layout-recognize-form-field`
- `@/interfaces/database/document`
- `react-i18next`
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

- Potential test files: `web/src/components/chunk-method-dialog/use-default-parser-values.ts`, `web/src/components/chunk-method-dialog/use-default-parser-values.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [use-default-parser-values.ts_kw.md](./use-default-parser-values.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.947305*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
