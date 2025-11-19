# File Documentation: test_decorator.py

## File Metadata
- **Path**: `test/unit_test/common/test_decorator.py`
- **Type**: Python Source Code
- **Size**: 2,255 bytes (2.20 KB)
- **Lines**: 80
- **Words**: 253
- **Characters**: 2,255
- **Last Modified**: 2025-11-19T02:13:24.020579
- **Extension**: `.py`

## Original Source

```python
#
#  Copyright 2025 The InfiniFlow Authors. All Rights Reserved.
#
#  Licensed under the Apache License, Version 2.0 (the "License");
#  you may not use this file except in compliance with the License.
#  You may obtain a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
#  Unless required by applicable law or agreed to in writing, software
#  distributed under the License is distributed on an "AS IS" BASIS,
#  WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#  See the License for the specific language governing permissions and
#  limitations under the License.
#

from common.decorator import singleton


# Test class for demonstration
@singleton
class TestClass:
    def __init__(self):
        self.counter = 0

    def increment(self):
        self.counter += 1
        return self.counter


# Test cases
class TestSingleton:

    def test_state_persistence(self):
        """Test that instance state persists across multiple calls"""
        instance1 = TestClass()
        instance1.increment()
        instance1.increment()

        instance2 = TestClass()
        assert instance2.counter == 2  # State should persist

    def test_multiple_calls_consistency(self):
        """Test consistency across multiple calls"""
        instances = [TestClass() for _ in range(5)]

        # All references should point to the same object
        first_instance = instances[0]
        for instance in instances:
            assert instance is first_instance

    def test_instance_methods_work(self):
        """Test that instance methods work correctly"""
        instance = TestClass()

        # Test method calls
        result1 = instance.increment()
        result2 = instance.increment()

        assert result1 == 3
        assert result2 == 4
        assert instance.counter == 4


# Test decorator itself
def test_singleton_decorator_returns_callable():
    """Test that the decorator returns a callable"""

    class PlainClass:
        pass

    decorated_class = singleton(PlainClass)

    # Should return a function
    assert callable(decorated_class)

    # Calling should return an instance of PlainClass
    instance = decorated_class()
    assert isinstance(instance, PlainClass)

```

## High-Level Overview

This is a Python Source Code located at `test/unit_test/common/test_decorator.py`.

Contains 3 class(es) and 6 function(s)/method(s).

## Structure Analysis

**Classes** (3): TestClass, TestSingleton, PlainClass
**Top-level Functions** (6): __init__, increment, test_state_persistence, test_multiple_calls_consistency, test_instance_methods_work, test_singleton_decorator_returns_callable

## Detailed Component Breakdown

### Class: `TestClass`

Methods (2): __init__, increment

### Class: `TestSingleton`

Methods (3): test_state_persistence, test_multiple_calls_consistency, test_instance_methods_work

### Class: `PlainClass`


## Dependencies & Imports

- `common.decorator`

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

- Type: Test file

## Testing

This appears to be a test file with approximately 4 test case(s).

## Keywords Extracted

11 keywords identified. See [test_decorator.py_kw.md](./test_decorator.py_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.539024*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
