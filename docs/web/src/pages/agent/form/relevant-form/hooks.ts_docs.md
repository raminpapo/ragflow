# File Documentation: hooks.ts

## File Metadata
- **Path**: `web/src/pages/agent/form/relevant-form/hooks.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,244 bytes (1.21 KB)
- **Lines**: 42
- **Words**: 129
- **Characters**: 1,240
- **Last Modified**: 2025-11-19T02:13:24.628586
- **Extension**: `.ts`

## Original Source

```typescript
import pick from 'lodash/pick';
import { useCallback, useEffect } from 'react';
import { IOperatorForm } from '../../interface';
import useGraphStore from '../../store';

export const useBuildRelevantOptions = () => {
  const nodes = useGraphStore((state) => state.nodes);

  const buildRelevantOptions = useCallback(
    (toList: string[]) => {
      return nodes
        .filter(
          (x) => !toList.some((y) => y === x.id), // filter out selected values ​​in other to fields from the current drop-down box options
        )
        .map((x) => ({ label: x.data.name, value: x.id }));
    },
    [nodes],
  );

  return buildRelevantOptions;
};

/**
 *  monitor changes in the connection and synchronize the target to the yes and no fields of the form
 *  similar to the categorize-form's useHandleFormValuesChange method
 * @param param0
 */
export const useWatchConnectionChanges = ({ nodeId, form }: IOperatorForm) => {
  const getNode = useGraphStore((state) => state.getNode);
  const node = getNode(nodeId);

  const watchFormChanges = useCallback(() => {
    if (node) {
      form?.setFieldsValue(pick(node, ['yes', 'no']));
    }
  }, [node, form]);

  useEffect(() => {
    watchFormChanges();
  }, [watchFormChanges]);
};

```

## High-Level Overview

*  monitor changes in the connection and synchronize the target to the yes and no fields of the form
 *  similar to the categorize-form's useHandleFormValuesChange method
 * @param param0

## Structure Analysis

**Exports** (2): useBuildRelevantOptions, useWatchConnectionChanges
**Imports** (4): lodash/pick, react, ../../interface, ../../store

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../interface`
- `../../store`
- `lodash/pick`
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

- Potential test files: `web/src/pages/agent/form/relevant-form/hooks.ts`, `web/src/pages/agent/form/relevant-form/hooks.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [hooks.ts_kw.md](./hooks.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.249756*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
