# File Documentation: index.html

## File Metadata
- **Path**: `chat_demo/index.html`
- **Type**: HTML Document
- **Size**: 1,086 bytes (1.06 KB)
- **Lines**: 19
- **Words**: 147
- **Characters**: 1,086
- **Last Modified**: 2025-11-19T02:13:23.739576
- **Extension**: `.html`

## Original Source

```html
<iframe src="http://localhost:9222/next-chats/widget?shared_id=9dcfc68696c611f0bb789b9b8b765d12&from=chat&auth=U4MDU3NzkwOTZjNzExZjBiYjc4OWI5Yj&mode=master&streaming=false"
  style="position:fixed;bottom:0;right:0;width:100px;height:100px;border:none;background:transparent;z-index:9999"
  frameborder="0" allow="microphone;camera"></iframe>
<script>
window.addEventListener('message',e=>{
  if(e.origin!=='http://localhost:9222')return;
  if(e.data.type==='CREATE_CHAT_WINDOW'){
    if(document.getElementById('chat-win'))return;
    const i=document.createElement('iframe');
    i.id='chat-win';i.src=e.data.src;
    i.style.cssText='position:fixed;bottom:104px;right:24px;width:380px;height:500px;border:none;background:transparent;z-index:9998;display:none';
    i.frameBorder='0';i.allow='microphone;camera';
    document.body.appendChild(i);
  }else if(e.data.type==='TOGGLE_CHAT'){
    const w=document.getElementById('chat-win');
    if(w)w.style.display=e.data.isOpen?'block':'none';
  }else if(e.data.type==='SCROLL_PASSTHROUGH')window.scrollBy(0,e.data.deltaY);
});
</script>
```

## High-Level Overview

This is a HTML Document located at `chat_demo/index.html`.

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

- Potential test files: `chat_demo/index.html`, `chat_demo/index.html`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [index.html_kw.md](./index.html_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:07.698523*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
