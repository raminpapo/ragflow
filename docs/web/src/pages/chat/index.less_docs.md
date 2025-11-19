# File Documentation: index.less

## File Metadata
- **Path**: `web/src/pages/chat/index.less`
- **Type**: Text File (.less)
- **Size**: 1,356 bytes (1.32 KB)
- **Lines**: 83
- **Words**: 121
- **Characters**: 1,356
- **Last Modified**: 2025-11-19T02:13:24.690587
- **Extension**: `.less`

## Original Source

```
.chatWrapper {
  height: 100%;
  width: 100%;

  .chatAppWrapper {
    width: 288px;
    padding: 26px;

    .chatAppContent {
      overflow-y: auto;
      width: 100%;
    }

    .chatAppCard {
      :global(.ant-card-body) {
        padding: 10px;
      }
      .cubeIcon {
        &:hover {
          cursor: pointer;
        }
      }
    }
    .chatAppCardSelected {
      :global(.ant-card-body) {
        background-color: @gray11;
        border-radius: 8px;
      }
    }
    .chatAppCardSelectedDark {
      :global(.ant-card-body) {
        background-color: rgba(255, 255, 255, 0.1);
        border-radius: 8px;
      }
    }
  }
  .chatTitleWrapper {
    width: 220px;
    padding: 26px 0;
  }

  .chatTitle {
    padding: 5px 15px;
  }

  .chatTitleContent {
    padding: 5px 10px;
    overflow: auto;
  }

  .chatSpin {
    :global(.ant-spin-container) {
      display: flex;
      flex-direction: column;
      gap: 10px;
    }
  }

  .chatTitleCard {
    :global(.ant-card-body) {
      padding: 8px;
    }
  }

  .chatTitleCardSelected {
    :global(.ant-card-body) {
      background-color: @gray11;
      border-radius: 8px;
    }
  }
  .chatTitleCardSelectedDark {
    :global(.ant-card-body) {
      background-color: rgba(255, 255, 255, 0.1);
      border-radius: 8px;
    }
  }

  .divider {
    margin: 0;
    height: 100%;
  }
}

```

## High-Level Overview

This is a Text File (.less) located at `web/src/pages/chat/index.less`.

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

- Potential test files: `web/src/pages/chat/index.less`, `web/src/pages/chat/index.less`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [index.less_kw.md](./index.less_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.894602*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
