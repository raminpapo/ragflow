# File Documentation: ragflow.https.conf

## File Metadata
- **Path**: `docker/nginx/ragflow.https.conf`
- **Type**: Text File (.conf)
- **Size**: 1,036 bytes (1.01 KB)
- **Lines**: 47
- **Words**: 118
- **Characters**: 1,036
- **Last Modified**: 2025-11-19T02:13:23.779577
- **Extension**: `.conf`

## Original Source

```
server {
    listen 80;
    server_name your-ragflow-domain.com;
    return 301 https://$host$request_uri;
}



server {
    listen 443 ssl;
    server_name your-ragflow-domain.com;

    ssl_certificate /etc/nginx/ssl/fullchain.pem;
    ssl_certificate_key /etc/nginx/ssl/privkey.pem;

    root /ragflow/web/dist;

    gzip on;
    gzip_min_length 1k;
    gzip_comp_level 9;
    gzip_types text/plain application/javascript application/x-javascript text/css application/xml text/javascript application/x-httpd-php image/jpeg image/gif image/png;
    gzip_vary on;
    gzip_disable "MSIE [1-6]\.";

    location ~ ^/api/v1/admin {
        proxy_pass http://ragflow:9381;
        include proxy.conf;
    }

    location ~ ^/(v1|api) {
        proxy_pass http://ragflow:9380;
        include proxy.conf;
    }


    location / {
        index index.html;
        try_files $uri $uri/ /index.html;
    }

    # Cache-Control: max-age~@~AExpires
    location ~ ^/static/(css|js|media)/ {
        expires 10y;
        access_log off;
    }
}

```

## High-Level Overview

This is a Text File (.conf) located at `docker/nginx/ragflow.https.conf`.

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

- Potential test files: `docker/nginx/ragflow.https.conf`, `docker/nginx/ragflow.https.conf`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [ragflow.https.conf_kw.md](./ragflow.https.conf_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.192662*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
