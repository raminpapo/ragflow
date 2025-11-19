# File Documentation: index.less

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-sidebar/index.less`
- **Type**: Text File (.less)
- **Size**: 1,121 bytes (1.09 KB)
- **Lines**: 64
- **Words**: 104
- **Characters**: 1,121
- **Last Modified**: 2025-11-19T02:13:24.547585
- **Extension**: `.less`

## Original Source

```
.sidebarWrapper {
  max-width: 288px;
  padding: 32px 24px 24px 24px;
  flex-direction: column;

  .sidebarTop {
    text-align: center;
    .knowledgeLogo {
    }
    .knowledgeTitle {
      font-size: 16px;
      line-height: 24px;
      font-weight: @fontWeight700;
      margin-bottom: 6px;
    }
    .knowledgeDescription {
      font-size: 12px;
      font-weight: @fontWeight600;
      color: @gray8;
      margin: 0;
    }
    padding-bottom: 20px;
  }
  .divider {
    height: 2px;
    background-image: linear-gradient(
      to right,
      @gray11 0%,
      @gray11 50%,
      transparent 50%
    );
    background-size: 10px 2px;
    background-repeat: repeat-x;
  }

  .menuWrapper {
    padding-top: 10px;

    .menu {
      border: none;
      font-size: @fontSize16;
      font-weight: @fontWeight600;
      :global(.ant-menu-item) {
        display: flex;
        align-items: center;
      }
    }

    .defaultWidth {
      width: 240px;
    }

    .minWidth {
      width: 50px;
    }

    .menuText {
      color: @gray3;
      font-size: @fontSize14;
      font-weight: @fontWeight700;
    }
  }
}

```

## High-Level Overview

This is a Text File (.less) located at `web/src/pages/add-knowledge/components/knowledge-sidebar/index.less`.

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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-sidebar/index.less`, `web/src/pages/add-knowledge/components/knowledge-sidebar/index.less`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [index.less_kw.md](./index.less_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.482705*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
