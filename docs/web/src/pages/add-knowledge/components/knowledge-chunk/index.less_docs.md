# File Documentation: index.less

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-chunk/index.less`
- **Type**: Text File (.less)
- **Size**: 1,193 bytes (1.17 KB)
- **Lines**: 93
- **Words**: 115
- **Characters**: 1,193
- **Last Modified**: 2025-11-19T02:13:24.525585
- **Extension**: `.less`

## Original Source

```
.chunkPage {
  padding: 24px;

  display: flex;
  // height: calc(100vh - 112px);
  flex-direction: column;

  .filter {
    margin: 10px 0;
    display: flex;
    height: 32px;
    justify-content: space-between;
  }

  .pagePdfWrapper {
    width: 60%;
  }

  .pageWrapper {
    width: 100%;
  }

  .pageContent {
    flex: 1;
    width: 100%;
    padding-right: 12px;
    overflow-y: auto;

    .spin {
      min-height: 400px;
    }
  }

  .documentPreview {
    width: 40%;
    height: 100%;
  }

  .chunkContainer {
    display: flex;
    height: calc(100vh - 332px);
  }

  .chunkOtherContainer {
    width: 100%;
  }

  .pageFooter {
    padding-top: 10px;
    height: 32px;
  }
}

.container {
  height: 100px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;

  .content {
    display: flex;
    justify-content: space-between;

    .context {
      flex: 1;
      // width: 207px;
      height: 88px;
      overflow: hidden;
    }
  }

  .footer {
    height: 20px;

    .text {
      margin-left: 10px;
    }
  }
}

.card {
  :global {
    .ant-card-body {
      padding: 10px;
      margin: 0;
    }

    margin-bottom: 10px;
  }

  cursor: pointer;
}

```

## High-Level Overview

This is a Text File (.less) located at `web/src/pages/add-knowledge/components/knowledge-chunk/index.less`.

## Structure Analysis

Structure analysis not available for this file type.

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-chunk/index.less`, `web/src/pages/add-knowledge/components/knowledge-chunk/index.less`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [index.less_kw.md](./index.less_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.291803*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
