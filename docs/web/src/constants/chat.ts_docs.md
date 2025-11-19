# File Documentation: chat.ts

## File Metadata
- **Path**: `web/src/constants/chat.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,054 bytes (1.03 KB)
- **Lines**: 41
- **Words**: 69
- **Characters**: 1,054
- **Last Modified**: 2025-11-19T02:13:24.481585
- **Extension**: `.ts`

## Original Source

```typescript
export enum MessageType {
  Assistant = 'assistant',
  User = 'user',
}

export enum ChatVariableEnabledField {
  TemperatureEnabled = 'temperatureEnabled',
  TopPEnabled = 'topPEnabled',
  PresencePenaltyEnabled = 'presencePenaltyEnabled',
  FrequencyPenaltyEnabled = 'frequencyPenaltyEnabled',
  MaxTokensEnabled = 'maxTokensEnabled',
}

export const variableEnabledFieldMap = {
  [ChatVariableEnabledField.TemperatureEnabled]: 'temperature',
  [ChatVariableEnabledField.TopPEnabled]: 'top_p',
  [ChatVariableEnabledField.PresencePenaltyEnabled]: 'presence_penalty',
  [ChatVariableEnabledField.FrequencyPenaltyEnabled]: 'frequency_penalty',
  [ChatVariableEnabledField.MaxTokensEnabled]: 'max_tokens',
};

export enum SharedFrom {
  Agent = 'agent',
  Chat = 'chat',
  Search = 'search',
}

export enum ChatSearchParams {
  DialogId = 'dialogId',
  ConversationId = 'conversationId',
  isNew = 'isNew',
}

export const EmptyConversationId = 'empty';

export enum DatasetMetadata {
  Disabled = 'disabled',
  Automatic = 'auto',
  Manual = 'manual',
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/constants/chat.ts`.

## Structure Analysis

**Exports** (7): enum, enum, variableEnabledFieldMap, enum, enum, EmptyConversationId, enum

## Detailed Component Breakdown

### Component/Function: `EmptyConversationId`


## Dependencies & Imports

No dependencies detected.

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

- Potential test files: `web/src/constants/chat.ts`, `web/src/constants/chat.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

14 keywords identified. See [chat.ts_kw.md](./chat.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.761813*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
