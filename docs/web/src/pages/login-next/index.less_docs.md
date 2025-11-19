# File Documentation: index.less

## File Metadata
- **Path**: `web/src/pages/login-next/index.less`
- **Type**: Text File (.less)
- **Size**: 1,511 bytes (1.48 KB)
- **Lines**: 79
- **Words**: 160
- **Characters**: 1,509
- **Last Modified**: 2025-11-19T02:13:24.777588
- **Extension**: `.less`

## Original Source

```
.mask-path {
  stroke-width: 8;
  ::after {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    stroke-dasharray: 660;
    stroke-dashoffset: 0;
    stroke: #d11818;
    stroke-width: 8;
    fill: none;
  }
}
@keyframes glow {
  0% {
    stroke-dashoffset: 0;
  }
  100% {
    stroke-dashoffset: -650;
  }
}

@keyframes highlight-flow {
  0% {
    stroke-dashoffset: 50;
  }
  100% {
    stroke-dashoffset: -600;
  } /* 15+300-30=285 */
}
.animate-glow {
  animation: glow 16s infinite linear;
}
.animate-highlight {
  animation: highlight-flow 16s linear infinite;
}

.paused {
  .animate-glow,
  .animate-highlight {
    animation-play-state: paused;
  }
}

//////////////////////////////////////////////////////////////////////////
.perspective-1000 {
  perspective: 1000px;
  -webkit-perspective: 1000px;
  overflow: hidden;
  min-height: 680px;
  display: flex;
  align-items: center;
  will-change: transform;
}
.transform-style-3d {
  transform-style: preserve-3d;
  -webkit-transform-style: preserve-3d;
  transition-duration: 0.4s;
  will-change: transform;
}
.backface-hidden {
  backface-visibility: hidden;
  -webkit-backface-visibility: hidden; /* Chrome、Safari */
  -moz-backface-visibility: hidden; /* Firefox */
  -ms-backface-visibility: hidden; /* Internet Explorer */
}

.rotate-y-180 {
  transform: rotateY(180deg);
  -webkit-transform: rotateY(180deg);
}
.rotate-y-0 {
  transform: rotateY(0deg);
  -webkit-transform: rotateY(0deg);
}

```

## High-Level Overview

This is a Text File (.less) located at `web/src/pages/login-next/index.less`.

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

- Potential test files: `web/src/pages/login-next/index.less`, `web/src/pages/login-next/index.less`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [index.less_kw.md](./index.less_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.742337*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
