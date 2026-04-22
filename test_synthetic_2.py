import yaml
import pytest


def test_recursive_mapping_with_self_reference():
    """Verify that a mapping can reference itself via an anchor/alias pair.

    A YAML document like:
        &anchor
        foo: *anchor
    defines a mapping anchored as 'anchor', with key 'foo' aliased back
    to the same mapping.  This must compose and construct without error,
    producing a recursive dict whose 'foo' value is the dict itself.
    """
    yaml_input = "&anchor\nfoo: *anchor\n"
    result = yaml.load(yaml_input, Loader=yaml.FullLoader)
    assert isinstance(result, dict)
    assert 'foo' in result
    # The value of 'foo' should be the same dict (recursive reference)
    assert result['foo'] is result
