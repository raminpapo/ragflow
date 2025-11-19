# Documentation: manifest.json

**Path**: `intergrations/extension_chrome/manifest.json`  
**Lines**: 35  
**Size**: 721 bytes  
**Type**: .json  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

JSON configuration file.

**Top-level keys** (10): manifest_version, name, description, version, options_page, permissions, background, action, content_scripts, icons

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `intergrations/extension_chrome/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_manifest.json`, `manifest_test.json`