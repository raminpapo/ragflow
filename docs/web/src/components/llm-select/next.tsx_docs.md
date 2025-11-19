# File Documentation: next.tsx

## File Metadata
- **Path**: `web/src/components/llm-select/next.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,502 bytes (2.44 KB)
- **Lines**: 74
- **Words**: 197
- **Characters**: 2,502
- **Last Modified**: 2025-11-19T02:13:24.437584
- **Extension**: `.tsx`

## Original Source

```tsx
import { LlmModelType } from '@/constants/knowledge';
import { useComposeLlmOptionsByModelTypes } from '@/hooks/llm-hooks';
import * as SelectPrimitive from '@radix-ui/react-select';
import { forwardRef, memo, useMemo, useState } from 'react';
import { useTranslation } from 'react-i18next';
import { LlmSettingFieldItems } from '../llm-setting-items/next';
import { Popover, PopoverContent, PopoverTrigger } from '../ui/popover';
import { Select, SelectTrigger, SelectValue } from '../ui/select';

export interface NextInnerLLMSelectProps {
  id?: string;
  value?: string;
  onInitialValue?: (value: string, option: any) => void;
  onChange?: (value: string) => void;
  disabled?: boolean;
  filter?: string;
  showSpeech2TextModel?: boolean;
}

const NextInnerLLMSelect = forwardRef<
  React.ElementRef<typeof SelectPrimitive.Trigger>,
  NextInnerLLMSelectProps
>(({ value, disabled, filter, showSpeech2TextModel = false }, ref) => {
  const { t } = useTranslation();
  const [isPopoverOpen, setIsPopoverOpen] = useState(false);

  const ttsModel = useMemo(() => {
    return showSpeech2TextModel ? [LlmModelType.Speech2text] : [];
  }, [showSpeech2TextModel]);

  const modelTypes = useMemo(() => {
    if (filter === LlmModelType.Chat) {
      return [LlmModelType.Chat];
    } else if (filter === LlmModelType.Image2text) {
      return [LlmModelType.Image2text, ...ttsModel];
    } else {
      return [LlmModelType.Chat, LlmModelType.Image2text, ...ttsModel];
    }
  }, [filter, ttsModel]);

  const modelOptions = useComposeLlmOptionsByModelTypes(modelTypes);

  return (
    <Select disabled={disabled} value={value}>
      <Popover open={isPopoverOpen} onOpenChange={setIsPopoverOpen}>
        <PopoverTrigger asChild>
          <SelectTrigger
            onClick={(e) => {
              e.preventDefault();
              setIsPopoverOpen(true);
            }}
            ref={ref}
          >
            <SelectValue placeholder={t('common.pleaseSelect')}>
              {
                modelOptions
                  .flatMap((x) => x.options)
                  .find((x) => x.value === value)?.label
              }
            </SelectValue>
          </SelectTrigger>
        </PopoverTrigger>
        <PopoverContent side={'left'}>
          <LlmSettingFieldItems options={modelOptions}></LlmSettingFieldItems>
        </PopoverContent>
      </Popover>
    </Select>
  );
});

NextInnerLLMSelect.displayName = 'LLMSelect';

export const NextLLMSelect = memo(NextInnerLLMSelect);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/llm-select/next.tsx`.

## Structure Analysis

**Exports** (2): interface, NextLLMSelect
**Imports** (8): @/constants/knowledge, @/hooks/llm-hooks, @radix-ui/react-select, react, react-i18next, ../llm-setting-items/next, ../ui/popover, ../ui/select

## Detailed Component Breakdown

### Component/Function: `NextInnerLLMSelect`

### Component/Function: `NextLLMSelect`


## Dependencies & Imports

- `../llm-setting-items/next`
- `../ui/popover`
- `../ui/select`
- `@/constants/knowledge`
- `@/hooks/llm-hooks`
- `@radix-ui/react-select`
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

- Potential test files: `web/src/components/llm-select/next.tsx`, `web/src/components/llm-select/next.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

14 keywords identified. See [next.tsx_kw.md](./next.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.251745*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
