# File Documentation: begin.mdx

## File Metadata
- **Path**: `docs/guides/agent/agent_component_reference/begin.mdx`
- **Type**: Text File (.mdx)
- **Size**: 3,832 bytes (3.74 KB)
- **Lines**: 81
- **Words**: 577
- **Characters**: 3,832
- **Last Modified**: 2025-11-19T02:13:23.785577
- **Extension**: `.mdx`

## Original Source

```
---
sidebar_position: 1
slug: /begin_component
---

# Begin component

The starting component in a workflow.

---

The **Begin** component sets an opening greeting or accepts inputs from the user. It is automatically populated onto the canvas when you create an agent, whether from a template or from scratch (from a blank template). There should be only one **Begin** component in the workflow.

## Scenarios

A **Begin** component is essential in all cases. Every agent includes a **Begin** component, which cannot be deleted.

## Configurations

Click the component to display its **Configuration** window. Here, you can set an opening greeting and the input parameters (global variables) for the agent.

### Mode

Mode defines how the workflow is triggered.

- Conversational: The agent is triggered from a conversation.
- Task: The agent starts without a conversation.

### Opening greeting

**Conversational mode only.**

An agent in conversational mode begins with an opening greeting. It is the agent's first message to the user in conversational mode, which can be a welcoming remark or an instruction to guide the user forward.

### Global variables

You can define global variables within the **Begin** component, which can be either mandatory or optional. Once set, users will need to provide values for these variables when engaging with the agent. Click **+ Add variable** to add a global variable, each with the following attributes:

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

:::note
You can tune document parsing and embedding efficiency by setting the environment variables `DOC_BULK_SIZE` and `EMBEDDING_BATCH_SIZE`.
:::

## Frequently asked questions

### Is the uploaded file in a dataset?

No. Files uploaded to an agent as input are not stored in a dataset and hence will not be processed using RAGFlow's built-in OCR, DLR or TSR models, or chunked using RAGFlow's built-in chunking methods.

### File size limit for an uploaded file

There is no _specific_ file size limit for a file uploaded to an agent. However, note that model providers typically have a default or explicit maximum token setting, which can range from 8196 to 128k: The plain text part of the uploaded file will be passed in as the key value, but if the file's token count exceeds this limit, the string will be truncated and incomplete.

:::tip NOTE
The variables `MAX_CONTENT_LENGTH` in `/docker/.env` and `client_max_body_size` in `/docker/nginx/nginx.conf` set the file size limit for each upload to a dataset or **File Management**. These settings DO NOT apply in this scenario.
:::

```

## High-Level Overview

This is a Text File (.mdx) located at `docs/guides/agent/agent_component_reference/begin.mdx`.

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

- Potential test files: `docs/guides/agent/agent_component_reference/begin.mdx`, `docs/guides/agent/agent_component_reference/begin.mdx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [begin.mdx_kw.md](./begin.mdx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.236606*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
