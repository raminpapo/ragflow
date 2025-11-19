# File Documentation: pdf-form-fields.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/parser-form/pdf-form-fields.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,445 bytes (1.41 KB)
- **Lines**: 46
- **Words**: 110
- **Characters**: 1,445
- **Last Modified**: 2025-11-19T02:13:24.625586
- **Extension**: `.tsx`

## Original Source

```tsx
import { ParseDocumentType } from '@/components/layout-recognize-form-field';
import { isEmpty } from 'lodash';
import { useEffect, useMemo } from 'react';
import { useFormContext, useWatch } from 'react-hook-form';
import { LanguageFormField, ParserMethodFormField } from './common-form-fields';
import { CommonProps } from './interface';
import { useSetInitialLanguage } from './use-set-initial-language';
import { buildFieldNameWithPrefix } from './utils';

export function PdfFormFields({ prefix }: CommonProps) {
  const form = useFormContext();

  const parseMethodName = buildFieldNameWithPrefix('parse_method', prefix);

  const parseMethod = useWatch({
    name: parseMethodName,
  });

  const languageShown = useMemo(() => {
    return (
      !isEmpty(parseMethod) &&
      parseMethod !== ParseDocumentType.DeepDOC &&
      parseMethod !== ParseDocumentType.PlainText &&
      parseMethod !== ParseDocumentType.TCADPParser
    );
  }, [parseMethod]);

  useSetInitialLanguage({ prefix, languageShown });

  useEffect(() => {
    if (isEmpty(form.getValues(parseMethodName))) {
      form.setValue(parseMethodName, ParseDocumentType.DeepDOC, {
        shouldValidate: true,
        shouldDirty: true,
      });
    }
  }, [form, parseMethodName]);

  return (
    <>
      <ParserMethodFormField prefix={prefix}></ParserMethodFormField>
      {languageShown && <LanguageFormField prefix={prefix}></LanguageFormField>}
    </>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/parser-form/pdf-form-fields.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): PdfFormFields
**Imports** (8): @/components/layout-recognize-form-field, lodash, react, react-hook-form, ./common-form-fields, ./interface, ./use-set-initial-language, ./utils

## Detailed Component Breakdown

### Component/Function: `PdfFormFields`


## Dependencies & Imports

- `./common-form-fields`
- `./interface`
- `./use-set-initial-language`
- `./utils`
- `@/components/layout-recognize-form-field`
- `lodash`
- `react-hook-form`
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

- Potential test files: `web/src/pages/agent/form/parser-form/pdf-form-fields.tsx`, `web/src/pages/agent/form/parser-form/pdf-form-fields.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [pdf-form-fields.tsx_kw.md](./pdf-form-fields.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.228221*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
