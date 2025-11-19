# File Documentation: content.js

## File Metadata
- **Path**: `intergrations/extension_chrome/content.js`
- **Type**: JavaScript Source Code
- **Size**: 1,863 bytes (1.82 KB)
- **Lines**: 69
- **Words**: 177
- **Characters**: 1,863
- **Last Modified**: 2025-11-19T02:13:23.820577
- **Extension**: `.js`

## Original Source

```javascript
(function () {
  const extractElementData = (el) => {
    const tag = el.tagName.toLowerCase();
    if (
      tag === "input" &&
      el.name !== "DXScript" &&
      el.name !== "DXMVCEditorsValues" &&
      el.name !== "DXCss"
    ) {
      return {
        type: "input",
        name: el.name,
        value:
          el.type === "checkbox" || el.type === "radio"
            ? el.checked
              ? el.value
              : null
            : el.value,
      };
    } else if (tag === "select") {
      const selectedOption = el.querySelector("option:checked");
      return {
        type: "select",
        name: el.name,
        value: selectedOption ? selectedOption.value : null,
      };
    } else if (tag.startsWith("h") && el.textContent.trim()) {
      return { type: "header", tag, content: el.textContent.trim() };
    } else if (
      ["label", "span", "p", "b", "strong"].includes(tag) &&
      el.textContent.trim()
    ) {
      return { type: tag, content: el.textContent.trim() };
    }
  };

  const getElementValues = (els) =>
    Array.from(els).map(extractElementData).filter(Boolean);

  const getIframeInputValues = (iframe) => {
    try {
      const iframeDoc = iframe.contentWindow.document;
      return getElementValues(
        iframeDoc.querySelectorAll("input, select, header, label, span, p")
      );
    } catch (e) {
      console.error("Can't access iframe:", e);
      return [];
    }
  };

  const inputValues = getElementValues(
    document.querySelectorAll("input, select, header, label, span, p")
  );
  const iframeInputValues = Array.from(document.querySelectorAll("iframe")).map(
    getIframeInputValues
  );

  return `
  ## input values\n
  \`\`\`json\n
  ${JSON.stringify(inputValues)}\n
  \`\`\`\n
  ## iframe input values\n
  \`\`\`json\n
  ${JSON.stringify(iframeInputValues)}\n
  \`\`\``;
})();

```

## High-Level Overview

This is a JavaScript Source Code located at `intergrations/extension_chrome/content.js`.

Contains 0 class(es) and approximately 4 function(s).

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

- Potential test files: `intergrations/extension_chrome/content.js`, `intergrations/extension_chrome/content.js`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [content.js_kw.md](./content.js_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.506232*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
