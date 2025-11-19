# File Documentation: config.ts

## File Metadata
- **Path**: `web/src/locales/config.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,472 bytes (2.41 KB)
- **Lines**: 84
- **Words**: 194
- **Characters**: 2,472
- **Last Modified**: 2025-11-19T02:13:24.506585
- **Extension**: `.ts`

## Original Source

```typescript
import i18n from 'i18next';
import LanguageDetector from 'i18next-browser-languagedetector';
import { initReactI18next } from 'react-i18next';

import { LanguageAbbreviation } from '@/constants/common';
import translation_de from './de';
import translation_en from './en';
import translation_es from './es';
import translation_fr from './fr';
import translation_id from './id';
import translation_ja from './ja';
import translation_pt_br from './pt-br';
import translation_ru from './ru';
import { createTranslationTable, flattenObject } from './until';
import translation_vi from './vi';
import translation_zh from './zh';
import translation_zh_traditional from './zh-traditional';

const resources = {
  [LanguageAbbreviation.En]: translation_en,
  [LanguageAbbreviation.Zh]: translation_zh,
  [LanguageAbbreviation.ZhTraditional]: translation_zh_traditional,
  [LanguageAbbreviation.Id]: translation_id,
  [LanguageAbbreviation.Ja]: translation_ja,
  [LanguageAbbreviation.Es]: translation_es,
  [LanguageAbbreviation.Vi]: translation_vi,
  [LanguageAbbreviation.Ru]: translation_ru,
  [LanguageAbbreviation.PtBr]: translation_pt_br,
  [LanguageAbbreviation.De]: translation_de,
  [LanguageAbbreviation.Fr]: translation_fr,
};
const enFlattened = flattenObject(translation_en);
const viFlattened = flattenObject(translation_vi);
const ruFlattened = flattenObject(translation_ru);
const esFlattened = flattenObject(translation_es);
const zhFlattened = flattenObject(translation_zh);
const jaFlattened = flattenObject(translation_ja);
const pt_brFlattened = flattenObject(translation_pt_br);
const zh_traditionalFlattened = flattenObject(translation_zh_traditional);
const deFlattened = flattenObject(translation_de);
const frFlattened = flattenObject(translation_fr);
export const translationTable = createTranslationTable(
  [
    enFlattened,
    viFlattened,
    ruFlattened,
    esFlattened,
    zhFlattened,
    zh_traditionalFlattened,
    jaFlattened,
    pt_brFlattened,
    deFlattened,
    frFlattened,
  ],
  [
    'English',
    'Vietnamese',
    'ru',
    'Spanish',
    'zh',
    'zh-TRADITIONAL',
    'ja',
    'pt-BR',
    'Deutsch',
    'French',
  ],
);
i18n
  .use(initReactI18next)
  .use(LanguageDetector)
  .init({
    detection: {
      lookupLocalStorage: 'lng',
    },
    supportedLngs: Object.values(LanguageAbbreviation),
    resources,
    fallbackLng: 'en',
    interpolation: {
      escapeValue: false,
    },
  });

export default i18n;

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/locales/config.ts`.

## Structure Analysis

**Exports** (2): translationTable, i18n
**Imports** (16): i18next, i18next-browser-languagedetector, react-i18next, @/constants/common, ./de, ./en, ./es, ./fr, ./id, ./ja, ./pt-br, ./ru, ./until, ./vi, ./zh, ./zh-traditional

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `./de`
- `./en`
- `./es`
- `./fr`
- `./id`
- `./ja`
- `./pt-br`
- `./ru`
- `./until`
- `./vi`
- `./zh-traditional`
- `./zh`
- `@/constants/common`
- `i18next-browser-languagedetector`
- `i18next`
- `react-i18next`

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

- Potential test files: `web/src/locales/config.ts`, `web/src/locales/config.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

17 keywords identified. See [config.ts_kw.md](./config.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.060903*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
