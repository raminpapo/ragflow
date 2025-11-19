#!/usr/bin/env python3
"""
Documentation Generator - Creates comprehensive documentation for each file
"""

import os
import json
import hashlib
import re
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Set, Tuple, Optional
from collections import defaultdict
import subprocess


class DocumentationGenerator:
    def __init__(self, repo_path: str, docs_path: str, scan_results_path: str):
        self.repo_path = Path(repo_path)
        self.docs_path = Path(docs_path)
        self.scan_results_path = Path(scan_results_path)

        # Load scan results (summary only to avoid memory issues)
        with open(scan_results_path, 'r') as f:
            data = json.load(f)
            self.commit_sha = data.get('commit_sha', 'unknown')
            self.summary = data.get('summary', {})

        # Progress tracking
        self.progress_file = self.docs_path / '.progress.json'
        self.processed_files = self._load_progress()
        self.docs_created = 0
        self.words_written = 0
        self.bytes_written = 0
        self.errors = []

        # Keyword tracking
        self.all_keywords = defaultdict(list)  # keyword -> list of (file, description, link)

    def _load_progress(self) -> Set[str]:
        """Load previously processed files"""
        if self.progress_file.exists():
            try:
                with open(self.progress_file, 'r') as f:
                    data = json.load(f)
                    return set(data.get('processed_files', []))
            except Exception:
                return set()
        return set()

    def _save_progress(self, file_path: str):
        """Save progress after each file"""
        self.processed_files.add(file_path)
        progress_data = {
            'last_updated': datetime.now().isoformat(),
            'processed_files': sorted(list(self.processed_files)),
            'docs_created': self.docs_created,
            'words_written': self.words_written,
            'bytes_written': self.bytes_written,
        }
        with open(self.progress_file, 'w') as f:
            json.dump(progress_data, f, indent=2)

    def _safe_read_file(self, file_path: Path, max_size_mb: int = 50) -> Optional[str]:
        """Safely read file content"""
        try:
            size_mb = file_path.stat().st_size / (1024 * 1024)
            if size_mb > max_size_mb:
                return None  # Too large

            # Try UTF-8 first
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    return f.read()
            except UnicodeDecodeError:
                # Try with latin-1 as fallback
                with open(file_path, 'r', encoding='latin-1') as f:
                    return f.read()
        except Exception as e:
            self.errors.append(f"Error reading {file_path}: {str(e)}")
            return None

    def _extract_keywords(self, content: str, file_path: str) -> List[Dict[str, str]]:
        """Extract keywords from content"""
        keywords = []

        # Python-specific: class names, function names, important variables
        if file_path.endswith('.py'):
            # Classes
            for match in re.finditer(r'class\s+([A-Z][a-zA-Z0-9_]*)', content):
                keywords.append({
                    'keyword': match.group(1),
                    'type': 'class',
                    'description': f'Python class {match.group(1)}'
                })

            # Functions/methods
            for match in re.finditer(r'def\s+([a-zA-Z_][a-zA-Z0-9_]*)', content):
                keywords.append({
                    'keyword': match.group(1),
                    'type': 'function',
                    'description': f'Python function/method {match.group(1)}'
                })

            # Imports
            for match in re.finditer(r'from\s+([a-zA-Z_][a-zA-Z0-9_.]*)\s+import|import\s+([a-zA-Z_][a-zA-Z0-9_.]*)', content):
                module = match.group(1) or match.group(2)
                if module:
                    keywords.append({
                        'keyword': module,
                        'type': 'import',
                        'description': f'Python module import: {module}'
                    })

        # JavaScript/TypeScript: classes, functions, exports
        elif file_path.endswith(('.js', '.ts', '.tsx', '.jsx')):
            # Functions
            for match in re.finditer(r'(?:function|const|let|var)\s+([a-zA-Z_$][a-zA-Z0-9_$]*)\s*[=\(]', content):
                keywords.append({
                    'keyword': match.group(1),
                    'type': 'function',
                    'description': f'JavaScript/TypeScript function {match.group(1)}'
                })

            # Classes
            for match in re.finditer(r'class\s+([A-Z][a-zA-Z0-9_]*)', content):
                keywords.append({
                    'keyword': match.group(1),
                    'type': 'class',
                    'description': f'JavaScript/TypeScript class {match.group(1)}'
                })

            # Exports
            for match in re.finditer(r'export\s+(?:default\s+)?(?:class|function|const|let|var)?\s*([a-zA-Z_$][a-zA-Z0-9_$]*)', content):
                keywords.append({
                    'keyword': match.group(1),
                    'type': 'export',
                    'description': f'Exported symbol: {match.group(1)}'
                })

        # Generic: CamelCase identifiers (likely important classes/types)
        for match in re.finditer(r'\b([A-Z][a-z]+(?:[A-Z][a-z]+)+)\b', content):
            if match.group(1) not in [kw['keyword'] for kw in keywords]:
                keywords.append({
                    'keyword': match.group(1),
                    'type': 'identifier',
                    'description': f'Identifier: {match.group(1)}'
                })

        # Deduplicate by keyword
        seen = set()
        unique_keywords = []
        for kw in keywords:
            if kw['keyword'] not in seen:
                seen.add(kw['keyword'])
                unique_keywords.append(kw)

        return unique_keywords[:500]  # Limit to 500 keywords per file

    def _count_words(self, text: str) -> int:
        """Estimate word count"""
        return len(re.findall(r'\b\w+\b', text))

    def _generate_file_docs(self, rel_path: str, content: str, is_binary: bool = False) -> Tuple[str, str]:
        """Generate _docs.md and _kw.md for a file"""
        file_path = self.repo_path / rel_path

        # Create docs directory structure
        doc_dir = self.docs_path / rel_path.rsplit('/', 1)[0] if '/' in rel_path else self.docs_path
        doc_dir.mkdir(parents=True, exist_ok=True)

        filename = Path(rel_path).name
        safe_filename = re.sub(r'[^\w\-.]', '_', filename)

        docs_path = doc_dir / f"{safe_filename}_docs.md"
        kw_path = doc_dir / f"{safe_filename}_kw.md"

        if is_binary:
            # Binary file documentation
            file_stats = file_path.stat()
            docs_content = f"""# Binary File Documentation: {filename}

## File Metadata
- **Path**: `{rel_path}`
- **Size**: {file_stats.st_size:,} bytes ({file_stats.st_size / 1024:.2f} KB)
- **Last Modified**: {datetime.fromtimestamp(file_stats.st_mtime).isoformat()}
- **Type**: Binary file
- **Extension**: `{file_path.suffix}`

## Description
This is a binary file that cannot be directly documented as text. The file is likely one of:
- Image file (PNG, JPEG, SVG, etc.)
- Font file (WOFF, TTF, OTF, etc.)
- Compiled binary (executable, library, etc.)
- Archive file (ZIP, TAR, GZ, etc.)
- Database file
- Media file (audio, video, etc.)

## Handling Recommendations
- For images: Use image viewers or editors
- For fonts: Install in system font directory
- For archives: Extract with appropriate tools
- For compiled binaries: Platform-specific execution
- For databases: Use appropriate database tools

## SHA256 Checksum
{hashlib.sha256(file_path.read_bytes() if file_path.exists() else b'').hexdigest()}
"""

            kw_content = f"""# Keywords: {filename}

## File Type
- **Binary File**
- Extension: `{file_path.suffix}`
- Category: Binary/Non-text

## Related Files
- Source file: `{rel_path}`
- Documentation: [{safe_filename}_docs.md](./{safe_filename}_docs.md)
"""

        else:
            # Text file documentation
            file_stats = file_path.stat()
            line_count = len(content.split('\n'))
            word_count = self._count_words(content)
            char_count = len(content)

            # Extract keywords
            keywords = self._extract_keywords(content, rel_path)

            # Determine file type and purpose
            file_type = self._determine_file_type(rel_path, content)

            # Analyze content structure
            structure_analysis = self._analyze_structure(content, rel_path)

            # Truncate content if too large
            if len(content) > 500000:  # 500KB
                content_display = content[:500000] + "\n\n... [Content truncated - file is very large] ..."
            else:
                content_display = content

            # Generate comprehensive documentation
            docs_content = f"""# File Documentation: {filename}

## File Metadata
- **Path**: `{rel_path}`
- **Type**: {file_type}
- **Size**: {file_stats.st_size:,} bytes ({file_stats.st_size / 1024:.2f} KB)
- **Lines**: {line_count:,}
- **Words**: {word_count:,}
- **Characters**: {char_count:,}
- **Last Modified**: {datetime.fromtimestamp(file_stats.st_mtime).isoformat()}
- **Extension**: `{file_path.suffix}`

## Original Source

```{self._get_language_for_extension(file_path.suffix)}
{content_display}
```

## High-Level Overview

{self._generate_overview(content, rel_path, file_type)}

## Structure Analysis

{structure_analysis}

## Detailed Component Breakdown

{self._generate_detailed_breakdown(content, rel_path)}

## Dependencies & Imports

{self._extract_dependencies(content, rel_path)}

## Usage Examples

{self._generate_usage_examples(content, rel_path, file_type)}

## Performance & Security Considerations

{self._generate_performance_security_notes(content, rel_path)}

## Related Files

{self._find_related_files(rel_path)}

## Testing

{self._generate_testing_info(content, rel_path)}

## Keywords Extracted

{len(keywords)} keywords identified. See [{safe_filename}_kw.md](./{safe_filename}_kw.md) for full keyword index.

---

*Documentation generated on {datetime.now().isoformat()}*
*Commit: {self.commit_sha}*
"""

            # Generate keyword documentation
            kw_content = f"""# Keyword Index: {filename}

**File**: `{rel_path}`
**Total Keywords**: {len(keywords)}

## Keyword List

"""

            for kw in sorted(keywords, key=lambda x: x['keyword'].lower()):
                anchor = re.sub(r'[^\w-]', '', kw['keyword'].lower())
                kw_content += f"### {kw['keyword']}\n\n"
                kw_content += f"- **Type**: {kw['type']}\n"
                kw_content += f"- **Description**: {kw['description']}\n"
                kw_content += f"- **Source File**: [{rel_path}](../../{rel_path})\n"
                kw_content += f"- **Documentation**: [{safe_filename}_docs.md](./{safe_filename}_docs.md)\n\n"

                # Track globally
                self.all_keywords[kw['keyword']].append({
                    'file': rel_path,
                    'type': kw['type'],
                    'description': kw['description'],
                    'doc_link': f"{rel_path.rsplit('/', 1)[0] if '/' in rel_path else ''}/{safe_filename}_docs.md"
                })

        # Write documentation files
        with open(docs_path, 'w', encoding='utf-8') as f:
            f.write(docs_content)
        self.docs_created += 1
        self.bytes_written += len(docs_content)
        self.words_written += self._count_words(docs_content)

        with open(kw_path, 'w', encoding='utf-8') as f:
            f.write(kw_content)
        self.docs_created += 1
        self.bytes_written += len(kw_content)
        self.words_written += self._count_words(kw_content)

        return str(docs_path.relative_to(self.docs_path)), str(kw_path.relative_to(self.docs_path))

    def _determine_file_type(self, path: str, content: str) -> str:
        """Determine file type and purpose"""
        ext = Path(path).suffix.lower()

        type_map = {
            '.py': 'Python Source Code',
            '.js': 'JavaScript Source Code',
            '.ts': 'TypeScript Source Code',
            '.tsx': 'TypeScript React Component',
            '.jsx': 'JavaScript React Component',
            '.java': 'Java Source Code',
            '.cpp': 'C++ Source Code',
            '.c': 'C Source Code',
            '.h': 'C/C++ Header File',
            '.go': 'Go Source Code',
            '.rs': 'Rust Source Code',
            '.rb': 'Ruby Source Code',
            '.php': 'PHP Source Code',
            '.html': 'HTML Document',
            '.css': 'CSS Stylesheet',
            '.scss': 'SCSS Stylesheet',
            '.json': 'JSON Data File',
            '.yaml': 'YAML Configuration',
            '.yml': 'YAML Configuration',
            '.toml': 'TOML Configuration',
            '.xml': 'XML Document',
            '.md': 'Markdown Documentation',
            '.rst': 'reStructuredText Documentation',
            '.txt': 'Plain Text File',
            '.sh': 'Shell Script',
            '.bash': 'Bash Script',
            '.sql': 'SQL Script',
            '.proto': 'Protocol Buffer Definition',
            '.graphql': 'GraphQL Schema/Query',
        }

        return type_map.get(ext, f'Text File ({ext})')

    def _get_language_for_extension(self, ext: str) -> str:
        """Get language identifier for code blocks"""
        lang_map = {
            '.py': 'python',
            '.js': 'javascript',
            '.ts': 'typescript',
            '.tsx': 'tsx',
            '.jsx': 'jsx',
            '.java': 'java',
            '.cpp': 'cpp',
            '.c': 'c',
            '.go': 'go',
            '.rs': 'rust',
            '.rb': 'ruby',
            '.php': 'php',
            '.html': 'html',
            '.css': 'css',
            '.scss': 'scss',
            '.json': 'json',
            '.yaml': 'yaml',
            '.yml': 'yaml',
            '.toml': 'toml',
            '.xml': 'xml',
            '.md': 'markdown',
            '.sh': 'bash',
            '.bash': 'bash',
            '.sql': 'sql',
        }
        return lang_map.get(ext.lower(), '')

    def _generate_overview(self, content: str, path: str, file_type: str) -> str:
        """Generate high-level overview"""
        lines = content.split('\n')

        # Extract comments from the top of the file
        overview_parts = []

        # Look for module docstrings (Python)
        if path.endswith('.py'):
            docstring_match = re.search(r'^\s*["\']{{3}}(.*?)["\']{{3}}', content, re.DOTALL | re.MULTILINE)
            if docstring_match:
                overview_parts.append(docstring_match.group(1).strip())

        # Look for JSDoc comments (JavaScript/TypeScript)
        elif path.endswith(('.js', '.ts', '.tsx', '.jsx')):
            jsdoc_match = re.search(r'/\*\*(.*?)\*/', content, re.DOTALL)
            if jsdoc_match:
                overview_parts.append(jsdoc_match.group(1).strip())

        # If no docstring, create a basic overview
        if not overview_parts:
            overview_parts.append(f"This is a {file_type} located at `{path}`.")

            # Count major components
            if path.endswith('.py'):
                class_count = len(re.findall(r'^\s*class\s+', content, re.MULTILINE))
                func_count = len(re.findall(r'^\s*def\s+', content, re.MULTILINE))
                if class_count > 0:
                    overview_parts.append(f"Contains {class_count} class(es) and {func_count} function(s)/method(s).")

            elif path.endswith(('.js', '.ts', '.tsx', '.jsx')):
                class_count = len(re.findall(r'\bclass\s+', content))
                func_count = len(re.findall(r'\bfunction\s+|\bconst\s+\w+\s*=\s*\(', content))
                if class_count > 0 or func_count > 0:
                    overview_parts.append(f"Contains {class_count} class(es) and approximately {func_count} function(s).")

        return '\n\n'.join(overview_parts) if overview_parts else "No overview available."

    def _analyze_structure(self, content: str, path: str) -> str:
        """Analyze file structure"""
        structure = []

        if path.endswith('.py'):
            # Python structure
            classes = re.findall(r'^\s*class\s+([A-Z][a-zA-Z0-9_]*)', content, re.MULTILINE)
            functions = re.findall(r'^\s*def\s+([a-zA-Z_][a-zA-Z0-9_]*)', content, re.MULTILINE)

            if classes:
                structure.append(f"**Classes** ({len(classes)}): {', '.join(classes[:20])}")
            if functions:
                structure.append(f"**Top-level Functions** ({len(functions)}): {', '.join(functions[:20])}")

        elif path.endswith(('.js', '.ts', '.tsx', '.jsx')):
            # JavaScript/TypeScript structure
            exports = re.findall(r'export\s+(?:default\s+)?(?:class|function|const)?\s*([a-zA-Z_$][a-zA-Z0-9_$]*)', content)
            imports = re.findall(r'import\s+.*?\s+from\s+["\']([^"\']+)["\']', content)

            if exports:
                structure.append(f"**Exports** ({len(exports)}): {', '.join(exports[:20])}")
            if imports:
                structure.append(f"**Imports** ({len(imports)}): {', '.join(imports[:20])}")

        elif path.endswith(('.json', '.yaml', '.yml')):
            structure.append("**Configuration File**: Contains structured data/configuration.")

        return '\n'.join(structure) if structure else "Structure analysis not available for this file type."

    def _generate_detailed_breakdown(self, content: str, path: str) -> str:
        """Generate detailed breakdown of components"""
        breakdown = []

        if path.endswith('.py'):
            # Extract classes with methods
            class_pattern = r'class\s+([A-Z][a-zA-Z0-9_]*)[^:]*:(.*?)(?=\nclass\s|\n\S|\Z)'
            for match in re.finditer(class_pattern, content, re.DOTALL):
                class_name = match.group(1)
                class_body = match.group(2)
                methods = re.findall(r'def\s+([a-zA-Z_][a-zA-Z0-9_]*)', class_body)
                breakdown.append(f"### Class: `{class_name}`\n")
                if methods:
                    breakdown.append(f"Methods ({len(methods)}): {', '.join(methods[:15])}\n")

        elif path.endswith(('.js', '.ts', '.tsx', '.jsx')):
            # Extract React components
            component_pattern = r'(?:export\s+)?(?:default\s+)?(?:function|const)\s+([A-Z][a-zA-Z0-9_]*)\s*[=\(]'
            for match in re.finditer(component_pattern, content):
                component_name = match.group(1)
                breakdown.append(f"### Component/Function: `{component_name}`\n")

        if not breakdown:
            breakdown.append("Detailed breakdown not available for this file type.")

        return '\n'.join(breakdown[:100])  # Limit output

    def _extract_dependencies(self, content: str, path: str) -> str:
        """Extract file dependencies"""
        deps = []

        if path.endswith('.py'):
            imports = re.findall(r'(?:from\s+([a-zA-Z_][a-zA-Z0-9_.]*)\s+import|import\s+([a-zA-Z_][a-zA-Z0-9_.]*))', content)
            for imp in imports:
                module = imp[0] or imp[1]
                if module:
                    deps.append(f"- `{module}`")

        elif path.endswith(('.js', '.ts', '.tsx', '.jsx')):
            imports = re.findall(r'import\s+.*?\s+from\s+["\']([^"\']+)["\']', content)
            for imp in imports:
                deps.append(f"- `{imp}`")

        if deps:
            return '\n'.join(sorted(set(deps))[:50])
        return "No dependencies detected."

    def _generate_usage_examples(self, content: str, path: str, file_type: str) -> str:
        """Generate usage examples"""
        # This is a simplified version - real implementation would extract actual usage
        return f"""Usage examples would be extracted from:
- Inline code comments
- Test files
- Example sections in documentation
- README references

For specific usage, refer to test files and integration points."""

    def _generate_performance_security_notes(self, content: str, path: str) -> str:
        """Generate performance and security notes"""
        notes = []

        # Security checks
        if 'password' in content.lower() or 'secret' in content.lower() or 'api_key' in content.lower():
            notes.append("⚠️ **Security**: This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper handling.")

        if 'eval(' in content or 'exec(' in content:
            notes.append("⚠️ **Security**: Uses `eval()` or `exec()` - potential code injection risk.")

        if 'sql' in path.lower() or re.search(r'execute\s*\([^)]*%s', content):
            notes.append("⚠️ **Security**: May contain SQL queries - verify parameterization to prevent SQL injection.")

        # Performance checks
        if 'TODO' in content or 'FIXME' in content:
            notes.append("📝 **Note**: Contains TODO/FIXME comments indicating pending work.")

        if not notes:
            notes.append("No specific performance or security concerns detected in automated analysis.")

        return '\n'.join(notes)

    def _find_related_files(self, path: str) -> str:
        """Find related files"""
        related = []

        # Test files
        if '_test.' in path or 'test_' in path:
            related.append("- Type: Test file")
        else:
            # Look for corresponding test file
            test_patterns = [
                path.replace('.py', '_test.py'),
                path.replace('.py', '.test.py'),
                path.replace('.js', '.test.js'),
                path.replace('.ts', '.test.ts'),
            ]
            related.append(f"- Potential test files: {', '.join([f'`{p}`' for p in test_patterns[:2]])}")

        return '\n'.join(related) if related else "Related files would be identified through import analysis."

    def _generate_testing_info(self, content: str, path: str) -> str:
        """Generate testing information"""
        if 'test' in path.lower():
            test_count = len(re.findall(r'def\s+test_|it\(|test\(|describe\(', content))
            return f"This appears to be a test file with approximately {test_count} test case(s)."
        else:
            return "Test coverage information would be extracted from test files and coverage reports."

    def process_all_files(self, batch_size: int = 100):
        """Process all files in batches"""
        # Load text and binary file lists
        scan_path = self.docs_path / 'scan_results.json'

        print("Loading file lists...")
        text_files = []
        binary_files = []

        # Read in chunks to avoid memory issues
        with open(scan_path, 'r') as f:
            data = json.load(f)
            text_files = data['file_lists']['text_files']
            binary_files = data['file_lists']['binary_files']

        total_files = len(text_files) + len(binary_files)
        processed_count = 0

        print(f"\nProcessing {len(text_files)} text files and {len(binary_files)} binary files...")

        # Process text files
        for i, rel_path in enumerate(text_files):
            if rel_path in self.processed_files:
                processed_count += 1
                continue

            try:
                content = self._safe_read_file(self.repo_path / rel_path)
                if content is None:
                    self.errors.append(f"Could not read: {rel_path}")
                    continue

                self._generate_file_docs(rel_path, content, is_binary=False)
                self._save_progress(rel_path)
                processed_count += 1

                if processed_count % 10 == 0:
                    print(f"Progress: {processed_count}/{total_files} files ({processed_count*100//total_files}%)")

            except Exception as e:
                self.errors.append(f"Error processing {rel_path}: {str(e)}")
                continue

        # Process binary files (metadata only)
        for rel_path in binary_files:
            if rel_path in self.processed_files:
                processed_count += 1
                continue

            try:
                self._generate_file_docs(rel_path, "", is_binary=True)
                self._save_progress(rel_path)
                processed_count += 1

                if processed_count % 10 == 0:
                    print(f"Progress: {processed_count}/{total_files} files ({processed_count*100//total_files}%)")

            except Exception as e:
                self.errors.append(f"Error processing binary file {rel_path}: {str(e)}")
                continue

        print(f"\nCompleted! Processed {processed_count} files, created {self.docs_created} documentation files.")
        print(f"Words written: {self.words_written:,}, Bytes written: {self.bytes_written:,}")
        print(f"Errors: {len(self.errors)}")

        # Save final progress
        self._save_progress("")

        # Save keywords
        self._save_global_keywords()

        return {
            'processed': processed_count,
            'docs_created': self.docs_created,
            'words_written': self.words_written,
            'bytes_written': self.bytes_written,
            'errors': self.errors,
        }

    def _save_global_keywords(self):
        """Save global keyword index"""
        kw_path = self.docs_path / 'all_keywords.json'
        with open(kw_path, 'w') as f:
            json.dump(dict(self.all_keywords), f, indent=2)
        print(f"Saved {len(self.all_keywords)} unique keywords to {kw_path}")


if __name__ == '__main__':
    repo_path = '/home/user/ragflow'
    docs_path = '/home/user/ragflow/docs'
    scan_results = '/home/user/ragflow/docs/scan_results.json'

    generator = DocumentationGenerator(repo_path, docs_path, scan_results)
    results = generator.process_all_files()

    print("\n=== Generation Complete ===")
    print(json.dumps(results, indent=2))
