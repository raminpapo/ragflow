# Documentation: presentation.tsx

**Path**: `web/src/pages/dataset/dataset-setting/configuration/presentation.tsx`  
**Lines**: 29  
**Size**: 826 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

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

export function PresentationConfiguration() {
  return (
    <MainContainer>
      <ConfigurationFormContainer>
        <LayoutRecognizeFormField></LayoutRecognizeFormField>
      </ConfigurationFormContainer>

      <ConfigurationFormContainer>
        <AutoKeywordsFormField></AutoKeywordsFormField>
        <AutoQuestionsFormField></AutoQuestionsFormField>
      </ConfigurationFormContainer>

      {/* <ConfigurationFormContainer>
        <TagItems></TagItems>
      </ConfigurationFormContainer> */}
    </MainContainer>
  );
}

```

## Overview

**Imports** (3 total):
```typescript
import {
import { LayoutRecognizeFormField } from '@/components/layout-recognize-form-field';
import {
```

**Functions/Constants** (1): PresentationConfiguration


## Detailed Component Walkthrough

### `PresentationConfiguration`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (1): @/components/layout-recognize-form-field

**Related Files in `web/src/pages/dataset/dataset-setting/configuration/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_presentation.tsx`, `presentation_test.tsx`