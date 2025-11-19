# File Documentation: manual.tsx

## File Metadata
- **Path**: `web/src/pages/dataset/dataset-setting/configuration/manual.tsx`
- **Type**: TypeScript React Component
- **Size**: 747 bytes (0.73 KB)
- **Lines**: 27
- **Words**: 42
- **Characters**: 747
- **Last Modified**: 2025-11-19T02:13:24.734587
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  AutoKeywordsFormField,
  AutoQuestionsFormField,
} from '@/components/auto-keywords-form-field';
import { LayoutRecognizeFormField } from '@/components/layout-recognize-form-field';
import {
  ConfigurationFormContainer,
  MainContainer,
} from '../configuration-form-container';

export function ManualConfiguration() {
  return (
    <MainContainer>
      <ConfigurationFormContainer>
        <LayoutRecognizeFormField></LayoutRecognizeFormField>
      </ConfigurationFormContainer>

      <ConfigurationFormContainer>
        <AutoKeywordsFormField></AutoKeywordsFormField>
        <AutoQuestionsFormField></AutoQuestionsFormField>
      </ConfigurationFormContainer>

      {/* <TagItems></TagItems> */}
    </MainContainer>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataset/dataset-setting/configuration/manual.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ManualConfiguration
**Imports** (1): @/components/layout-recognize-form-field

## Detailed Component Breakdown

### Component/Function: `ManualConfiguration`


## Dependencies & Imports

- `@/components/layout-recognize-form-field`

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

- Potential test files: `web/src/pages/dataset/dataset-setting/configuration/manual.tsx`, `web/src/pages/dataset/dataset-setting/configuration/manual.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [manual.tsx_kw.md](./manual.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.303997*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
