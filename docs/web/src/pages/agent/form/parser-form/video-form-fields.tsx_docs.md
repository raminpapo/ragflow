# Documentation: video-form-fields.tsx

**Path**: `web/src/pages/agent/form/parser-form/video-form-fields.tsx`  
**Lines**: 39  
**Size**: 908 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (3 total):
```typescript
import { LlmModelType } from '@/constants/knowledge';
import { useComposeLlmOptionsByModelTypes } from '@/hooks/llm-hooks';
import {
```

**Functions/Constants** (4): AudioFormFields, modelOptions, VideoFormFields, modelOptions


## Detailed Component Walkthrough

### `AudioFormFields`
**Type**: Function/Component
**Parameters**: `{ prefix }: OutputFormatFormFieldProps`

### `VideoFormFields`
**Type**: Function/Component
**Parameters**: `{ prefix }: OutputFormatFormFieldProps`


## Dependencies and Relationships

**External Dependencies** (2): @/constants/knowledge, @/hooks/llm-hooks

**Related Files in `web/src/pages/agent/form/parser-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_video-form-fields.tsx`, `video-form-fields_test.tsx`