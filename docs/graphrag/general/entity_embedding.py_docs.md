# File Documentation: entity_embedding.py

## File Metadata
- **Path**: `graphrag/general/entity_embedding.py`
- **Type**: Python Source Code
- **Size**: 1,871 bytes (1.83 KB)
- **Lines**: 66
- **Words**: 197
- **Characters**: 1,871
- **Last Modified**: 2025-11-19T02:13:23.808577
- **Extension**: `.py`

## Original Source

```python
# Copyright (c) 2024 Microsoft Corporation.
# Licensed under the MIT License
"""
Reference:
 - [graphrag](https://github.com/microsoft/graphrag)
"""

from typing import Any
import numpy as np
import networkx as nx
from dataclasses import dataclass
from graphrag.general.leiden import stable_largest_connected_component
import graspologic as gc


@dataclass
class NodeEmbeddings:
    """Node embeddings class definition."""

    nodes: list[str]
    embeddings: np.ndarray


def embed_node2vec(
    graph: nx.Graph | nx.DiGraph,
    dimensions: int = 1536,
    num_walks: int = 10,
    walk_length: int = 40,
    window_size: int = 2,
    iterations: int = 3,
    random_seed: int = 86,
) -> NodeEmbeddings:
    """Generate node embeddings using Node2Vec."""
    # generate embedding
    lcc_tensors = gc.embed.node2vec_embed(  # type: ignore
        graph=graph,
        dimensions=dimensions,
        window_size=window_size,
        iterations=iterations,
        num_walks=num_walks,
        walk_length=walk_length,
        random_seed=random_seed,
    )
    return NodeEmbeddings(embeddings=lcc_tensors[0], nodes=lcc_tensors[1])


def run(graph: nx.Graph, args: dict[str, Any]) -> dict:
    """Run method definition."""
    if args.get("use_lcc", True):
        graph = stable_largest_connected_component(graph)

    # create graph embedding using node2vec
    embeddings = embed_node2vec(
        graph=graph,
        dimensions=args.get("dimensions", 1536),
        num_walks=args.get("num_walks", 10),
        walk_length=args.get("walk_length", 40),
        window_size=args.get("window_size", 2),
        iterations=args.get("iterations", 3),
        random_seed=args.get("random_seed", 86),
    )

    pairs = zip(embeddings.nodes, embeddings.embeddings.tolist(), strict=True)
    sorted_pairs = sorted(pairs, key=lambda x: x[0])

    return dict(sorted_pairs)
```

## High-Level Overview

This is a Python Source Code located at `graphrag/general/entity_embedding.py`.

Contains 1 class(es) and 2 function(s)/method(s).

## Structure Analysis

**Classes** (1): NodeEmbeddings
**Top-level Functions** (2): embed_node2vec, run

## Detailed Component Breakdown

### Class: `NodeEmbeddings`


## Dependencies & Imports

- `dataclasses`
- `graphrag.general.leiden`
- `graspologic`
- `networkx`
- `numpy`
- `typing`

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

- Potential test files: `graphrag/general/entity_embedding_test.py`, `graphrag/general/entity_embedding.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [entity_embedding.py_kw.md](./entity_embedding.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.407842*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
