# Documentation: popup.js

**Path**: `intergrations/extension_chrome/popup.js`  
**Lines**: 25  
**Size**: 826 bytes  
**Type**: .js  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```js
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

## Overview

**Functions/Constants** (3): iframeSrc, iframe, getHtml


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `intergrations/extension_chrome/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_popup.js`, `popup_test.js`