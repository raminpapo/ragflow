# File Documentation: constants.tsx

## File Metadata
- **Path**: `web/src/pages/user-setting/constants.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,299 bytes (1.27 KB)
- **Lines**: 49
- **Words**: 110
- **Characters**: 1,299
- **Last Modified**: 2025-11-19T02:13:24.810588
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  ApiIcon,
  LogOutIcon,
  ModelProviderIcon,
  PasswordIcon,
  ProfileIcon,
  TeamIcon,
} from '@/assets/icon/next-icon';
import { IconFont } from '@/components/icon-font';
import { LLMFactory } from '@/constants/llm';
import { UserSettingRouteKey } from '@/constants/setting';
import { MonitorOutlined } from '@ant-design/icons';

export const UserSettingIconMap = {
  [UserSettingRouteKey.Profile]: <ProfileIcon />,
  [UserSettingRouteKey.Password]: <PasswordIcon />,
  [UserSettingRouteKey.Model]: <ModelProviderIcon />,
  [UserSettingRouteKey.System]: <MonitorOutlined style={{ fontSize: 24 }} />,
  [UserSettingRouteKey.Team]: <TeamIcon />,
  [UserSettingRouteKey.Logout]: <LogOutIcon />,
  [UserSettingRouteKey.Api]: <ApiIcon />,
  [UserSettingRouteKey.MCP]: (
    <IconFont name="mcp" className="size-6"></IconFont>
  ),
};

export * from '@/constants/setting';

export const LocalLlmFactories = [
  LLMFactory.Ollama,
  LLMFactory.Xinference,
  LLMFactory.LocalAI,
  LLMFactory.LMStudio,
  LLMFactory.OpenAiAPICompatible,
  LLMFactory.TogetherAI,
  LLMFactory.Replicate,
  LLMFactory.OpenRouter,
  LLMFactory.HuggingFace,
  LLMFactory.GPUStack,
  LLMFactory.ModelScope,
  LLMFactory.VLLM,
];

export enum TenantRole {
  Owner = 'owner',
  Invite = 'invite',
  Normal = 'normal',
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/user-setting/constants.tsx`.

## Structure Analysis

**Exports** (3): UserSettingIconMap, LocalLlmFactories, enum
**Imports** (4): @/components/icon-font, @/constants/llm, @/constants/setting, @ant-design/icons

## Detailed Component Breakdown

### Component/Function: `UserSettingIconMap`

### Component/Function: `LocalLlmFactories`


## Dependencies & Imports

- `@/components/icon-font`
- `@/constants/llm`
- `@/constants/setting`
- `@ant-design/icons`

## Usage Examples

Usage examples would be extracted from:
- Inline code comments
- Test files
- Example sections in documentation
- README references

For specific usage, refer to test files and integration points.

## Performance & Security Considerations

⚠️ **Security**: This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper handling.

## Related Files

- Potential test files: `web/src/pages/user-setting/constants.tsx`, `web/src/pages/user-setting/constants.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

16 keywords identified. See [constants.tsx_kw.md](./constants.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.059923*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
