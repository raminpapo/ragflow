# File Documentation: naive.tsx

## File Metadata
- **Path**: `web/src/pages/dataset/dataset-setting/configuration/naive.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,240 bytes (1.21 KB)
- **Lines**: 33
- **Words**: 81
- **Characters**: 1,240
- **Last Modified**: 2025-11-19T02:13:24.734587
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  AutoKeywordsFormField,
  AutoQuestionsFormField,
} from '@/components/auto-keywords-form-field';
import { DelimiterFormField } from '@/components/delimiter-form-field';
import { ExcelToHtmlFormField } from '@/components/excel-to-html-form-field';
import { LayoutRecognizeFormField } from '@/components/layout-recognize-form-field';
import { MaxTokenNumberFormField } from '@/components/max-token-number-from-field';
import {
  ConfigurationFormContainer,
  MainContainer,
} from '../configuration-form-container';
import { EnableTocToggle } from './common-item';

export function NaiveConfiguration() {
  return (
    <MainContainer>
      <ConfigurationFormContainer>
        <LayoutRecognizeFormField></LayoutRecognizeFormField>
        <MaxTokenNumberFormField initialValue={512}></MaxTokenNumberFormField>
        <DelimiterFormField></DelimiterFormField>
        <EnableTocToggle />
      </ConfigurationFormContainer>
      <ConfigurationFormContainer>
        <AutoKeywordsFormField></AutoKeywordsFormField>
        <AutoQuestionsFormField></AutoQuestionsFormField>
        <ExcelToHtmlFormField></ExcelToHtmlFormField>
        {/* <TagItems></TagItems> */}
      </ConfigurationFormContainer>
    </MainContainer>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataset/dataset-setting/configuration/naive.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): NaiveConfiguration
**Imports** (5): @/components/delimiter-form-field, @/components/excel-to-html-form-field, @/components/layout-recognize-form-field, @/components/max-token-number-from-field, ./common-item

## Detailed Component Breakdown

### Component/Function: `NaiveConfiguration`


## Dependencies & Imports

- `./common-item`
- `@/components/delimiter-form-field`
- `@/components/excel-to-html-form-field`
- `@/components/layout-recognize-form-field`
- `@/components/max-token-number-from-field`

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

- Potential test files: `web/src/pages/dataset/dataset-setting/configuration/naive.tsx`, `web/src/pages/dataset/dataset-setting/configuration/naive.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [naive.tsx_kw.md](./naive.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.307801*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
