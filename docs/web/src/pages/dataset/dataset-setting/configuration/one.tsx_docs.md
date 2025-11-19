# Documentation: one.tsx

**Path**: `web/src/pages/dataset/dataset-setting/configuration/one.tsx`  
**Lines**: 21  
**Size**: 624 bytes  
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
import { ConfigurationFormContainer } from '../configuration-form-container';

export function OneConfiguration() {
  return (
    <ConfigurationFormContainer>
      <LayoutRecognizeFormField></LayoutRecognizeFormField>
      <>
        <AutoKeywordsFormField></AutoKeywordsFormField>
        <AutoQuestionsFormField></AutoQuestionsFormField>
      </>

      {/* <TagItems></TagItems> */}
    </ConfigurationFormContainer>
  );
}

```

## Overview

**Imports** (3 total):
```typescript
import {
import { LayoutRecognizeFormField } from '@/components/layout-recognize-form-field';
import { ConfigurationFormContainer } from '../configuration-form-container';
```

**Functions/Constants** (1): OneConfiguration


## Detailed Component Walkthrough

### `OneConfiguration`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (1): @/components/layout-recognize-form-field
**Relative Imports** (1): ../configuration-form-container

**Related Files in `web/src/pages/dataset/dataset-setting/configuration/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_one.tsx`, `one_test.tsx`