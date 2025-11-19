# File Documentation: manifest.json

## File Metadata
- **Path**: `intergrations/extension_chrome/manifest.json`
- **Type**: JSON Data File
- **Size**: 721 bytes (0.70 KB)
- **Lines**: 35
- **Words**: 69
- **Characters**: 721
- **Last Modified**: 2025-11-19T02:13:23.822577
- **Extension**: `.json`

## Original Source

```json
{
  "manifest_version": 3,
  "name": "Ragflow Extension",
  "description": "Ragflow for Chrome",
  "version": "1.0",
  "options_page": "options.html",

  "permissions": ["activeTab", "scripting", "storage"],
  "background": {
    "service_worker": "background.js"
  },

  "action": {
    "default_popup": "popup.html",
    "default_icon": {
      "16": "icons/icon-16x16.png",
      "48": "icons/icon-48x48.png",
      "128": "icons/icon-128x128.png"
    }
  },

  "content_scripts": [
    {
      "matches": ["<all_urls>"],
      "js": ["content.js"],
      "css": ["styles/popup.css"]
    }
  ],
  "icons": {
    "16": "icons/icon-16x16.png",
    "48": "icons/icon-48x48.png",
    "128": "icons/icon-128x128.png"
  }
}

```

## High-Level Overview

This is a JSON Data File located at `intergrations/extension_chrome/manifest.json`.

## Structure Analysis

**Configuration File**: Contains structured data/configuration.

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

- Potential test files: `intergrations/extension_chrome/manifest.json`, `intergrations/extension_chrome/manifest.json`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [manifest.json_kw.md](./manifest.json_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.507868*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
