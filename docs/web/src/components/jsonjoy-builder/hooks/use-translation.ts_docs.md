# File Documentation: use-translation.ts

## File Metadata
- **Path**: `web/src/components/jsonjoy-builder/hooks/use-translation.ts`
- **Type**: TypeScript Source Code
- **Size**: 520 bytes (0.51 KB)
- **Lines**: 19
- **Words**: 53
- **Characters**: 520
- **Last Modified**: 2025-11-19T02:13:24.424584
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/components/jsonjoy-builder/hooks/use-translation.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): useTranslation, formatTranslation
**Imports** (3): react, ../i18n/locales/en, ../i18n/translation-context

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../i18n/locales/en`
- `../i18n/translation-context`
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

- Potential test files: `web/src/components/jsonjoy-builder/hooks/use-translation.ts`, `web/src/components/jsonjoy-builder/hooks/use-translation.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [use-translation.ts_kw.md](./use-translation.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.155027*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
