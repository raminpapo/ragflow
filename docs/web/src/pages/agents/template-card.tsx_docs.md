# File Documentation: template-card.tsx

## File Metadata
- **Path**: `web/src/pages/agents/template-card.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,983 bytes (1.94 KB)
- **Lines**: 57
- **Words**: 223
- **Characters**: 1,983
- **Last Modified**: 2025-11-19T02:13:24.683587
- **Extension**: `.tsx`

## Original Source

```tsx
import { RAGFlowAvatar } from '@/components/ragflow-avatar';
import { Button } from '@/components/ui/button';
import { Card, CardContent } from '@/components/ui/card';
import { IFlowTemplate } from '@/interfaces/database/agent';
import i18n from '@/locales/config';
import { useCallback, useMemo } from 'react';
import { useTranslation } from 'react-i18next';
interface IProps {
  data: IFlowTemplate;
  isCreate?: boolean;
  showModal(record: IFlowTemplate): void;
}

export function TemplateCard({ data, showModal }: IProps) {
  const { t } = useTranslation();

  const handleClick = useCallback(() => {
    showModal(data);
  }, [data, showModal]);

  const language = useMemo(() => {
    return i18n.language || 'en';
  }, []) as 'en' | 'zh' | 'de';

  return (
    <Card className="border-colors-outline-neutral-standard group relative min-h-40">
      <CardContent className="p-4 ">
        <div className="flex justify-start items-center gap-4 mb-4">
          <RAGFlowAvatar
            className="w-7 h-7"
            avatar={data.avatar ? data.avatar : 'https://github.com/shadcn.png'}
            name={data?.title[language] || 'CN'}
          ></RAGFlowAvatar>
          <div
            className="text-[18px] font-bold break-words hyphens-auto overflow-hidden"
            lang={language}
          >
            {data?.title[language]}
          </div>
        </div>
        <p className="break-words hypens-auto" lang={language}>
          {data?.description[language]}
        </p>
        <div className="group-hover:bg-gradient-to-t from-black/70 from-10% via-black/0 via-50% to-black/0 w-full h-full group-hover:block absolute top-0 left-0 hidden rounded-xl">
          <Button
            variant="default"
            className="w-1/3 absolute bottom-4 right-4 left-4 justify-center text-center m-auto"
            onClick={handleClick}
          >
            {t('flow.useTemplate')}
          </Button>
        </div>
      </CardContent>
    </Card>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agents/template-card.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): TemplateCard
**Imports** (7): @/components/ragflow-avatar, @/components/ui/button, @/components/ui/card, @/interfaces/database/agent, @/locales/config, react, react-i18next

## Detailed Component Breakdown

### Component/Function: `TemplateCard`


## Dependencies & Imports

- `@/components/ragflow-avatar`
- `@/components/ui/button`
- `@/components/ui/card`
- `@/interfaces/database/agent`
- `@/locales/config`
- `react-i18next`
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

- Potential test files: `web/src/pages/agents/template-card.tsx`, `web/src/pages/agents/template-card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [template-card.tsx_kw.md](./template-card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.813755*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
