# File Documentation: video-form-fields.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/parser-form/video-form-fields.tsx`
- **Type**: TypeScript React Component
- **Size**: 908 bytes (0.89 KB)
- **Lines**: 39
- **Words**: 56
- **Characters**: 908
- **Last Modified**: 2025-11-19T02:13:24.626586
- **Extension**: `.tsx`

## Original Source

```tsx
import { LlmModelType } from '@/constants/knowledge';
import { useComposeLlmOptionsByModelTypes } from '@/hooks/llm-hooks';
import {
  LargeModelFormField,
  OutputFormatFormFieldProps,
} from './common-form-fields';

export function AudioFormFields({ prefix }: OutputFormatFormFieldProps) {
  const modelOptions = useComposeLlmOptionsByModelTypes([
    LlmModelType.Speech2text,
  ]);

  return (
    <>
      {/* Multimodal Model */}
      <LargeModelFormField
        prefix={prefix}
        options={modelOptions}
      ></LargeModelFormField>
    </>
  );
}

export function VideoFormFields({ prefix }: OutputFormatFormFieldProps) {
  const modelOptions = useComposeLlmOptionsByModelTypes([
    LlmModelType.Image2text,
  ]);

  return (
    <>
      {/* Multimodal Model */}
      <LargeModelFormField
        prefix={prefix}
        options={modelOptions}
      ></LargeModelFormField>
    </>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/parser-form/video-form-fields.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): AudioFormFields, VideoFormFields
**Imports** (2): @/constants/knowledge, @/hooks/llm-hooks

## Detailed Component Breakdown

### Component/Function: `AudioFormFields`

### Component/Function: `VideoFormFields`


## Dependencies & Imports

- `@/constants/knowledge`
- `@/hooks/llm-hooks`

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

- Potential test files: `web/src/pages/agent/form/parser-form/video-form-fields.tsx`, `web/src/pages/agent/form/parser-form/video-form-fields.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [video-form-fields.tsx_kw.md](./video-form-fields.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.238368*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
