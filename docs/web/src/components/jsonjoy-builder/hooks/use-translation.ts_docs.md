# Documentation: use-translation.ts

**Path**: `web/src/components/jsonjoy-builder/hooks/use-translation.ts`  
**Lines**: 19  
**Size**: 520 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useContext } from 'react';
import { en } from '../i18n/locales/en';
import { TranslationContext } from '../i18n/translation-context';

export function useTranslation() {
  const translation = useContext(TranslationContext);
  return translation ?? en;
}

export function formatTranslation(
  template: string,
  values: Record<string, string | number>,
) {
  return template.replace(/\{(\w+)\}/g, (_, key) => {
    const value = values[key];
    return value !== undefined ? String(value) : `{${key}}`;
  });
}

```

## Overview

**Imports** (3 total):
```typescript
import { useContext } from 'react';
import { en } from '../i18n/locales/en';
import { TranslationContext } from '../i18n/translation-context';
```

**Functions/Constants** (4): useTranslation, translation, formatTranslation, value


## Detailed Component Walkthrough

### `useTranslation`
**Type**: Function/Component

### `formatTranslation`
**Type**: Function/Component
**Parameters**: `
  template: string,
  values: Record<string, string | number>,
`


## Dependencies and Relationships

**External Dependencies** (1): react
**Relative Imports** (2): ../i18n/locales/en, ../i18n/translation-context

**Related Files in `web/src/components/jsonjoy-builder/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-translation.ts`, `use-translation_test.ts`