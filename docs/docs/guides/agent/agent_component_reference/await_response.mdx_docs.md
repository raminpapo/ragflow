# File Documentation: await_response.mdx

## File Metadata
- **Path**: `docs/guides/agent/agent_component_reference/await_response.mdx`
- **Type**: Text File (.mdx)
- **Size**: 2,301 bytes (2.25 KB)
- **Lines**: 57
- **Words**: 325
- **Characters**: 2,301
- **Last Modified**: 2025-11-19T02:13:23.785577
- **Extension**: `.mdx`

## Original Source

```
---
sidebar_position: 5
slug: /await_response
---

# Await response component

A component that halts the workflow and awaits user input.

---

An **Await response** component halts the workflow, initiating a conversation and collecting key information via predefined forms.

## Scenarios

An **Await response** component is essential where you need to display the agent's responses or require user-computer interaction.

## Configurations

### Guiding question

Whether to show the message defined in the **Message** field.

### Message

The static message to send out. 

Click **+ Add message** to add message options. When multiple messages are supplied, the **Message** component randomly selects one to send.

### Input

You can define global variables within the **Await response** component, which can be either mandatory or optional. Once set, users will need to provide values for these variables when engaging with the agent. Click **+** to add a global variable, each with the following attributes:

- **Name**: _Required_  
  A descriptive name providing additional details about the variable.  
- **Type**: _Required_  
  The type of the variable:
  - **Single-line text**: Accepts a single line of text without line breaks.
  - **Paragraph text**: Accepts multiple lines of text, including line breaks.
  - **Dropdown options**: Requires the user to select a value for this variable from a dropdown menu. And you are required to set _at least_ one option for the dropdown menu.
  - **file upload**: Requires the user to upload one or multiple files.
  - **Number**: Accepts a number as input.
  - **Boolean**: Requires the user to toggle between on and off.
- **Key**: _Required_  
  The unique variable name.
- **Optional**: A toggle indicating whether the variable is optional.

:::tip NOTE
To pass in parameters from a client, call:

- HTTP method [Converse with agent](../../../references/http_api_reference.md#converse-with-agent), or
- Python method [Converse with agent](../../../references/python_api_reference.md#converse-with-agent).
  :::

:::danger IMPORTANT
If you set the key type as **file**, ensure the token count of the uploaded file does not exceed your model provider's maximum token limit; otherwise, the plain text in your file will be truncated and incomplete.
:::
```

## High-Level Overview

This is a Text File (.mdx) located at `docs/guides/agent/agent_component_reference/await_response.mdx`.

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

- Potential test files: `docs/guides/agent/agent_component_reference/await_response.mdx`, `docs/guides/agent/agent_component_reference/await_response.mdx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [await_response.mdx_kw.md](./await_response.mdx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.234476*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
