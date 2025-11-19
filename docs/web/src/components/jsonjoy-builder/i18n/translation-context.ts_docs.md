# File Documentation: translation-context.ts

## File Metadata
- **Path**: `web/src/components/jsonjoy-builder/i18n/translation-context.ts`
- **Type**: TypeScript Source Code
- **Size**: 199 bytes (0.19 KB)
- **Lines**: 6
- **Words**: 22
- **Characters**: 199
- **Last Modified**: 2025-11-19T02:13:24.427584
- **Extension**: `.ts`

## Original Source

```typescript
import { createContext } from 'react';
import { en } from './locales/en';
import type { Translation } from './translation-keys.ts';

export const TranslationContext = createContext<Translation>(en);

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/components/jsonjoy-builder/i18n/translation-context.ts`.

## Structure Analysis

**Exports** (1): TranslationContext
**Imports** (3): react, ./locales/en, ./translation-keys.ts

## Detailed Component Breakdown

### Component/Function: `TranslationContext`


## Dependencies & Imports

- `./locales/en`
- `./translation-keys.ts`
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

- Potential test files: `web/src/components/jsonjoy-builder/i18n/translation-context.ts`, `web/src/components/jsonjoy-builder/i18n/translation-context.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

1 keywords identified. See [translation-context.ts_kw.md](./translation-context.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.175274*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
