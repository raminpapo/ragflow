# File Documentation: repo_book_generator.py

## File Metadata
- **Path**: `repo_book_generator.py`
- **Type**: Python Source Code
- **Size**: 6,903 bytes (6.74 KB)
- **Lines**: 202
- **Words**: 649
- **Characters**: 6,903
- **Last Modified**: 2025-11-19T02:14:53.183586
- **Extension**: `.py`

## Original Source

```python
#!/usr/bin/env python3
"""
Repo Book Generator - Comprehensive Repository Documentation Tool
Generates complete documentation tree for the entire repository.
"""

import os
import json
import hashlib
import mimetypes
import re
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Set, Tuple
import subprocess


class RepoBookGenerator:
    def __init__(self, repo_path: str, docs_path: str):
        self.repo_path = Path(repo_path)
        self.docs_path = Path(docs_path)
        self.commit_sha = self._get_commit_sha()
        self.files_scanned = 0
        self.docs_created = 0
        self.words_estimated = 0
        self.bytes_written = 0
        self.errors = []

        # Classification categories
        self.text_files = []
        self.binary_files = []
        self.large_files = []
        self.skipped_files = []

        # Exclusion patterns
        self.exclude_patterns = [
            r'\.git/',
            r'node_modules/',
            r'__pycache__/',
            r'\.pyc$',
            r'dist/',
            r'build/',
            r'\.venv/',
            r'venv/',
            r'\.egg-info/',
            r'\.coverage',
            r'\.pytest_cache/',
            r'\.next/',
            r'\.nuxt/',
        ]

        # Binary file extensions
        self.binary_extensions = {
            '.png', '.jpg', '.jpeg', '.gif', '.bmp', '.ico', '.svg',
            '.pdf', '.zip', '.tar', '.gz', '.bz2', '.xz', '.7z',
            '.exe', '.dll', '.so', '.dylib', '.bin',
            '.woff', '.woff2', '.ttf', '.eot', '.otf',
            '.mp3', '.mp4', '.avi', '.mov', '.wav',
            '.pyc', '.pyo', '.class', '.o', '.a',
            '.db', '.sqlite', '.sqlite3',
        }

        # Text file extensions (for validation)
        self.text_extensions = {
            '.py', '.js', '.ts', '.tsx', '.jsx', '.java', '.cpp', '.c', '.h', '.hpp',
            '.go', '.rs', '.rb', '.php', '.swift', '.kt', '.scala',
            '.html', '.css', '.scss', '.sass', '.less',
            '.json', '.yaml', '.yml', '.toml', '.xml', '.ini', '.conf', '.cfg',
            '.md', '.txt', '.rst', '.adoc',
            '.sh', '.bash', '.zsh', '.fish',
            '.sql', '.graphql', '.proto',
            '.Dockerfile', '.dockerignore', '.gitignore', '.env',
        }

    def _get_commit_sha(self) -> str:
        """Get current git commit SHA"""
        try:
            result = subprocess.run(
                ['git', 'rev-parse', 'HEAD'],
                cwd=self.repo_path,
                capture_output=True,
                text=True,
                check=True
            )
            return result.stdout.strip()
        except Exception as e:
            return f"unknown-{hashlib.sha256(str(datetime.now()).encode()).hexdigest()[:16]}"

    def _should_exclude(self, path: str) -> bool:
        """Check if file should be excluded"""
        for pattern in self.exclude_patterns:
            if re.search(pattern, path):
                return True
        return False

    def _is_binary(self, file_path: Path) -> bool:
        """Determine if file is binary"""
        # Check extension first
        if file_path.suffix.lower() in self.binary_extensions:
            return True

        # Try to read first 8KB and check for null bytes
        try:
            with open(file_path, 'rb') as f:
                chunk = f.read(8192)
                if b'\x00' in chunk:
                    return True
        except Exception:
            return True

        return False

    def _is_large(self, file_path: Path, threshold_mb: int = 10) -> bool:
        """Check if file is larger than threshold"""
        try:
            size_mb = file_path.stat().st_size / (1024 * 1024)
            return size_mb > threshold_mb
        except Exception:
            return False

    def scan_repository(self) -> Dict:
        """Scan repository and classify all files"""
        print(f"Scanning repository: {self.repo_path}")

        for root, dirs, files in os.walk(self.repo_path):
            # Skip excluded directories
            dirs[:] = [d for d in dirs if not self._should_exclude(os.path.join(root, d))]

            for file in files:
                file_path = Path(root) / file
                rel_path = file_path.relative_to(self.repo_path)

                # Skip if matches exclusion patterns
                if self._should_exclude(str(rel_path)):
                    self.skipped_files.append(str(rel_path))
                    continue

                self.files_scanned += 1

                # Classify file
                if self._is_binary(file_path):
                    self.binary_files.append(str(rel_path))
                elif self._is_large(file_path):
                    self.large_files.append(str(rel_path))
                else:
                    self.text_files.append(str(rel_path))

        print(f"Scanned {self.files_scanned} files:")
        print(f"  - Text files: {len(self.text_files)}")
        print(f"  - Binary files: {len(self.binary_files)}")
        print(f"  - Large files: {len(self.large_files)}")
        print(f"  - Skipped files: {len(self.skipped_files)}")

        return {
            'files_scanned': self.files_scanned,
            'text_files': len(self.text_files),
            'binary_files': len(self.binary_files),
            'large_files': len(self.large_files),
            'skipped_files': len(self.skipped_files),
        }

    def get_file_list(self) -> Dict[str, List[str]]:
        """Get categorized file lists"""
        return {
            'text_files': sorted(self.text_files),
            'binary_files': sorted(self.binary_files),
            'large_files': sorted(self.large_files),
            'skipped_files': sorted(self.skipped_files),
        }

    def save_scan_results(self, output_file: str = 'scan_results.json'):
        """Save scan results to JSON"""
        output_path = self.docs_path / output_file
        results = {
            'repo_path': str(self.repo_path),
            'commit_sha': self.commit_sha,
            'scan_timestamp': datetime.now().isoformat(),
            'summary': {
                'files_scanned': self.files_scanned,
                'text_files': len(self.text_files),
                'binary_files': len(self.binary_files),
                'large_files': len(self.large_files),
                'skipped_files': len(self.skipped_files),
            },
            'file_lists': self.get_file_list(),
        }

        with open(output_path, 'w') as f:
            json.dump(results, f, indent=2)

        print(f"Scan results saved to: {output_path}")
        return output_path


if __name__ == '__main__':
    repo_path = '/home/user/ragflow'
    docs_path = '/home/user/ragflow/docs'

    generator = RepoBookGenerator(repo_path, docs_path)
    generator.scan_repository()
    generator.save_scan_results()

```

## High-Level Overview

This is a Python Source Code located at `repo_book_generator.py`.

Contains 1 class(es) and 8 function(s)/method(s).

## Structure Analysis

**Classes** (1): RepoBookGenerator
**Top-level Functions** (8): __init__, _get_commit_sha, _should_exclude, _is_binary, _is_large, scan_repository, get_file_list, save_scan_results

## Detailed Component Breakdown

### Class: `RepoBookGenerator`

Methods (8): __init__, _get_commit_sha, _should_exclude, _is_binary, _is_large, scan_repository, get_file_list, save_scan_results


## Dependencies & Imports

- `datetime`
- `hashlib`
- `json`
- `mimetypes`
- `os`
- `pathlib`
- `re`
- `subprocess`
- `typing`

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

- Potential test files: `repo_book_generator_test.py`, `repo_book_generator.test.py`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

18 keywords identified. See [repo_book_generator.py_kw.md](./repo_book_generator.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:09.900720*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
