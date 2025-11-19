# Documentation: Dockerfile

**Path**: `sandbox/sandbox_base_image/nodejs/Dockerfile`  
**Lines**: 18  
**Size**: 374 bytes  
**Type**:   

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```
FROM node:24-bookworm-slim

RUN npm config set registry https://registry.npmmirror.com

# RUN grep -rl 'deb.debian.org' /etc/apt/ | xargs sed -i 's|http[s]*://deb.debian.org|https://mirrors.ustc.edu.cn|g' && \
#     apt-get update && \
#     apt-get install -y curl gcc make


WORKDIR /app

COPY package.json package-lock.json .

RUN npm install

CMD ["sleep", "infinity"]


```

## Overview

File with 18 lines and 374 bytes.

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `sandbox/sandbox_base_image/nodejs/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_Dockerfile`, `Dockerfile_test`