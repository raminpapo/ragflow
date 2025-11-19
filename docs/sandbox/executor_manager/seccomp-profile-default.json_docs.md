# Documentation: seccomp-profile-default.json

**Path**: `sandbox/executor_manager/seccomp-profile-default.json`  
**Lines**: 56  
**Size**: 970 bytes  
**Type**: .json  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```json
{
  "defaultAction": "SCMP_ACT_ERRNO",
  "archMap": [
    {
      "architecture": "SCMP_ARCH_X86_64",
      "subArchitectures": [
        "SCMP_ARCH_X86",
        "SCMP_ARCH_X32"
      ]
    }
  ],
  "syscalls": [
    {
      "names": [
        "read",
        "write",
        "exit",
        "sigreturn",
        "brk",
        "mmap",
        "munmap",
        "rt_sigaction",
        "rt_sigprocmask",
        "futex",
        "clone",
        "execve",
        "arch_prctl",
        "access",
        "openat",
        "close",
        "stat",
        "fstat",
        "lstat",
        "getpid",
        "gettid",
        "getuid",
        "getgid",
        "geteuid",
        "getegid",
        "clock_gettime",
        "nanosleep",
        "uname",
        "writev",
        "readlink",
        "getrandom",
        "statx",
        "faccessat2",
        "pread64",
        "pwrite64",
        "rt_sigreturn"
      ],
      "action": "SCMP_ACT_ALLOW"
    }
  ]
}

```

## Overview

JSON configuration file.

**Top-level keys** (3): defaultAction, archMap, syscalls

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `sandbox/executor_manager/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_seccomp-profile-default.json`, `seccomp-profile-default_test.json`