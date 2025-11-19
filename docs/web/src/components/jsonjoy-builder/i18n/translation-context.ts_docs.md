# Documentation: translation-context.ts

**Path**: `web/src/components/jsonjoy-builder/i18n/translation-context.ts`  
**Lines**: 6  
**Size**: 199 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { createContext } from 'react';
import { en } from './locales/en';
import type { Translation } from './translation-keys.ts';

export const TranslationContext = createContext<Translation>(en);

```

## Overview

**Imports** (3 total):
```typescript
import { createContext } from 'react';
import { en } from './locales/en';
import type { Translation } from './translation-keys.ts';
```

**Functions/Constants** (1): TranslationContext


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (1): react
**Relative Imports** (2): ./locales/en, ./translation-keys.ts

**Related Files in `web/src/components/jsonjoy-builder/i18n/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_translation-context.ts`, `translation-context_test.ts`