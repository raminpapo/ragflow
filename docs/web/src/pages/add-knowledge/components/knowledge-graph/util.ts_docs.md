# File Documentation: util.ts

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-graph/util.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,428 bytes (2.37 KB)
- **Lines**: 95
- **Words**: 276
- **Characters**: 2,428
- **Last Modified**: 2025-11-19T02:13:24.535585
- **Extension**: `.ts`

## Original Source

```typescript
import { isEmpty } from 'lodash';
import { v4 as uuid } from 'uuid';

class KeyGenerator {
  idx = 0;
  chars: string[] = [];
  constructor() {
    const chars = Array(26)
      .fill(1)
      .map((x, idx) => String.fromCharCode(97 + idx)); // 26 char
    this.chars = chars;
  }
  generateKey() {
    const key = this.chars[this.idx];
    this.idx++;
    return key;
  }
}

// Classify nodes based on edge relationships
export class Converter {
  keyGenerator;
  dict: Record<string, string> = {}; // key is node id, value is combo
  constructor() {
    this.keyGenerator = new KeyGenerator();
  }
  buildDict(edges: { source: string; target: string }[]) {
    edges.forEach((x) => {
      if (this.dict[x.source] && !this.dict[x.target]) {
        this.dict[x.target] = this.dict[x.source];
      } else if (!this.dict[x.source] && this.dict[x.target]) {
        this.dict[x.source] = this.dict[x.target];
      } else if (!this.dict[x.source] && !this.dict[x.target]) {
        this.dict[x.source] = this.dict[x.target] =
          this.keyGenerator.generateKey();
      }
    });
    return this.dict;
  }
  buildNodesAndCombos(nodes: any[], edges: any[]) {
    this.buildDict(edges);
    const nextNodes = nodes.map((x) => ({ ...x, combo: this.dict[x.id] }));

    const combos = Object.values(this.dict).reduce<any[]>((pre, cur) => {
      if (pre.every((x) => x.id !== cur)) {
        pre.push({
          id: cur,
          data: {
            label: `Combo ${cur}`,
          },
        });
      }
      return pre;
    }, []);

    return { nodes: nextNodes, combos };
  }
}

export const isDataExist = (data: any) => {
  return (
    data?.data && typeof data?.data !== 'boolean' && !isEmpty(data?.data?.graph)
  );
};

const findCombo = (communities: string[]) => {
  const combo = Array.isArray(communities) ? communities[0] : undefined;
  return combo;
};

export const buildNodesAndCombos = (nodes: any[]) => {
  const combos: any[] = [];
  nodes.forEach((x) => {
    const combo = findCombo(x?.communities);
    if (combo && combos.every((y) => y.data.label !== combo)) {
      combos.push({
        isCombo: true,
        id: uuid(),
        data: {
          label: combo,
        },
      });
    }
  });

  const nextNodes = nodes.map((x) => {
    return {
      ...x,
      combo: combos.find((y) => y.data.label === findCombo(x?.communities))?.id,
    };
  });

  return { nodes: nextNodes, combos };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/add-knowledge/components/knowledge-graph/util.ts`.

Contains 2 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (3): Converter, isDataExist, buildNodesAndCombos
**Imports** (2): lodash, uuid

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `lodash`
- `uuid`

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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-graph/util.ts`, `web/src/pages/add-knowledge/components/knowledge-graph/util.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [util.ts_kw.md](./util.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.377862*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
