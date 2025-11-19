# File Documentation: use-change-node-name.ts

## File Metadata
- **Path**: `web/src/pages/agent/hooks/use-change-node-name.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,984 bytes (2.91 KB)
- **Lines**: 121
- **Words**: 248
- **Characters**: 2,984
- **Last Modified**: 2025-11-19T02:13:24.662587
- **Extension**: `.ts`

## Original Source

```typescript
import message from '@/components/ui/message';
import { trim } from 'lodash';
import {
  ChangeEvent,
  Dispatch,
  SetStateAction,
  useCallback,
  useEffect,
  useMemo,
  useState,
} from 'react';
import { Operator } from '../constant';
import useGraphStore from '../store';
import { getAgentNodeTools } from '../utils';

export function useHandleTooNodeNameChange({
  id,
  name,
  setName,
}: {
  id?: string;
  name?: string;
  setName: Dispatch<SetStateAction<string>>;
}) {
  const { clickedToolId, findUpstreamNodeById, updateNodeForm } = useGraphStore(
    (state) => state,
  );
  const agentNode = findUpstreamNodeById(id);
  const tools = getAgentNodeTools(agentNode);

  const previousName = useMemo(() => {
    const tool = tools.find((x) => x.component_name === clickedToolId);
    return tool?.name || tool?.component_name;
  }, [clickedToolId, tools]);

  const handleToolNameBlur = useCallback(() => {
    const trimmedName = trim(name);
    const existsSameName = tools.some((x) => x.name === trimmedName);
    if (trimmedName === '' || existsSameName) {
      if (existsSameName && previousName !== name) {
        message.error('The name cannot be repeated');
      }
      setName(previousName || '');
      return;
    }

    if (agentNode?.id) {
      const nextTools = tools.map((x) => {
        if (x.component_name === clickedToolId) {
          return {
            ...x,
            name,
          };
        }
        return x;
      });
      updateNodeForm(agentNode?.id, nextTools, ['tools']);
    }
  }, [
    agentNode?.id,
    clickedToolId,
    name,
    previousName,
    setName,
    tools,
    updateNodeForm,
  ]);

  return { handleToolNameBlur, previousToolName: previousName };
}

export const useHandleNodeNameChange = ({
  id,
  data,
}: {
  id?: string;
  data: any;
}) => {
  const [name, setName] = useState<string>('');
  const { updateNodeName, nodes, getOperatorTypeFromId } = useGraphStore(
    (state) => state,
  );
  const previousName = data?.name;
  const isToolNode = getOperatorTypeFromId(id) === Operator.Tool;

  const { handleToolNameBlur, previousToolName } = useHandleTooNodeNameChange({
    id,
    name,
    setName,
  });

  const handleNameBlur = useCallback(() => {
    const existsSameName = nodes.some((x) => x.data.name === name);
    if (trim(name) === '' || existsSameName) {
      if (existsSameName && previousName !== name) {
        message.error('The name cannot be repeated');
      }
      setName(previousName);
      return;
    }

    if (id) {
      updateNodeName(id, name);
    }
  }, [name, id, updateNodeName, previousName, nodes]);

  const handleNameChange = useCallback((e: ChangeEvent<any>) => {
    setName(e.target.value);
  }, []);

  useEffect(() => {
    setName(isToolNode ? previousToolName : previousName);
  }, [isToolNode, previousName, previousToolName]);

  return {
    name,
    handleNameBlur: isToolNode ? handleToolNameBlur : handleNameBlur,
    handleNameChange,
  };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/hooks/use-change-node-name.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): useHandleTooNodeNameChange, useHandleNodeNameChange
**Imports** (5): @/components/ui/message, lodash, ../constant, ../store, ../utils

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../constant`
- `../store`
- `../utils`
- `@/components/ui/message`
- `lodash`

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

- Potential test files: `web/src/pages/agent/hooks/use-change-node-name.ts`, `web/src/pages/agent/hooks/use-change-node-name.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

15 keywords identified. See [use-change-node-name.ts_kw.md](./use-change-node-name.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.538831*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
