# Documentation: content.js

**Path**: `intergrations/extension_chrome/content.js`  
**Lines**: 69  
**Size**: 1863 bytes  
**Type**: .js  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```js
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

## Overview

**Functions/Constants** (8): extractElementData, tag, selectedOption, getElementValues, getIframeInputValues, iframeDoc, inputValues, iframeInputValues


## Detailed Component Walkthrough

### `extractElementData`
**Type**: Function/Component
**Parameters**: `el`

### `getElementValues`
**Type**: Function/Component
**Parameters**: `els`

### `getIframeInputValues`
**Type**: Function/Component
**Parameters**: `iframe`


## Dependencies and Relationships


**Related Files in `intergrations/extension_chrome/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_content.js`, `content_test.js`