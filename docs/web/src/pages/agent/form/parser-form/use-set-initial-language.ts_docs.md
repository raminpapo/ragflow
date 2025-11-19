# Documentation: use-set-initial-language.ts

**Path**: `web/src/pages/agent/form/parser-form/use-set-initial-language.ts`  
**Lines**: 30  
**Size**: 793 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { crossLanguageOptions } from '@/components/cross-language-form-field';
import { isEmpty } from 'lodash';
import { useEffect } from 'react';
import { useFormContext } from 'react-hook-form';
import { buildFieldNameWithPrefix } from './utils';

export function useSetInitialLanguage({
  prefix,
  languageShown,
}: {
  prefix: string;
  languageShown: boolean;
}) {
  const form = useFormContext();
  const lang = form.getValues(buildFieldNameWithPrefix('lang', prefix));

  useEffect(() => {
    if (languageShown && isEmpty(lang)) {
      form.setValue(
        buildFieldNameWithPrefix('lang', prefix),
        crossLanguageOptions[0].value,
        {
          shouldValidate: true,
          shouldDirty: true,
        },
      );
    }
  }, [form, lang, languageShown, prefix]);
}

```

## Overview

**Imports** (5 total):
```typescript
import { crossLanguageOptions } from '@/components/cross-language-form-field';
import { isEmpty } from 'lodash';
import { useEffect } from 'react';
import { useFormContext } from 'react-hook-form';
import { buildFieldNameWithPrefix } from './utils';
```

**Functions/Constants** (3): useSetInitialLanguage, form, lang


## Detailed Component Walkthrough

### `useSetInitialLanguage`
**Type**: Function/Component
**Parameters**: `{
  prefix,
  languageShown,
}: {
  prefix: string;
  languageShown: boolean;
}`


## Dependencies and Relationships

**External Dependencies** (4): @/components/cross-language-form-field, lodash, react, react-hook-form
**Relative Imports** (1): ./utils

**Related Files in `web/src/pages/agent/form/parser-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-set-initial-language.ts`, `use-set-initial-language_test.ts`