# File Documentation: popup.js

## File Metadata
- **Path**: `intergrations/extension_chrome/popup.js`
- **Type**: JavaScript Source Code
- **Size**: 826 bytes (0.81 KB)
- **Lines**: 25
- **Words**: 78
- **Characters**: 826
- **Last Modified**: 2025-11-19T02:13:23.822577
- **Extension**: `.js`

## Original Source

```javascript
document.addEventListener("DOMContentLoaded", () => {
  chrome.storage.sync.get(["baseURL", "from", "auth", "sharedID"], (result) => {
    if (result.baseURL && result.sharedID && result.from && result.auth) {
      const iframeSrc = `${result.baseURL}chat/share?shared_id=${result.sharedID}&from=${result.from}&auth=${result.auth}`;
      const iframe = document.querySelector("iframe");
      iframe.src = iframeSrc;
    }
  });
  chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
    chrome.scripting.executeScript(
      {
        target: { tabId: tabs[0].id },
        files: ["content.js"],
      },
      (results) => {
        if (results && results[0]) {
          const getHtml = document.getElementById("getHtml");
          getHtml.value = results[0].result;

        }
      }
    );
  });
});

```

## High-Level Overview

This is a JavaScript Source Code located at `intergrations/extension_chrome/popup.js`.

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

- Potential test files: `intergrations/extension_chrome/popup.js`, `intergrations/extension_chrome/popup.js`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [popup.js_kw.md](./popup.js_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.514794*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
