from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError
from referencing import Registry, Resource
from referencing.exceptions import Unresolvable, NoSuchResource
from referencing.jsonschema import DRAFT202012


_DIALECT = "https://json-schema.org/draft/2020-12/schema"
_REFERENCE_KEYS = ("$ref", "$dynamicRef", "$recursiveRef")


def _check_keywords(schema):
    pending = [schema]
    while pending:
        value = pending.pop()
        if isinstance(value, dict):
            for key, child in value.items():
                if key in _REFERENCE_KEYS and (not isinstance(child, str) or not child.startswith("#")):
                    raise ValueError("external reference")
                if key == "$schema" and child != _DIALECT:
                    raise ValueError("unsupported dialect")
                pending.append(child)
        elif isinstance(value, list):
            pending.extend(value)


def _check_references(schema, registry):
    root = Resource.from_contents(schema, default_specification=DRAFT202012)
    pending = [(root, registry.resolver_with_root(root))]
    while pending:
        resource, resolver = pending.pop()
        if isinstance(resource.contents, dict):
            for keyword in _REFERENCE_KEYS:
                if keyword in resource.contents:
                    resolver.lookup(resource.contents[keyword])
        for child in resource.subresources():
            pending.append((child, resolver.in_subresource(child)))


def perform(request):
    if not isinstance(request, dict) or set(request) != {"schema", "instance"}:
        raise ValueError("expected schema and instance")
    schema = request["schema"]
    if not isinstance(schema, dict):
        raise ValueError("expected schema object")
    _check_keywords(schema)
    registry = Registry()
    try:
        Draft202012Validator.check_schema(schema)
        _check_references(schema, registry)
        valid = Draft202012Validator(schema, registry=registry).is_valid(request["instance"])
    except (SchemaError, Unresolvable, NoSuchResource, RecursionError) as error:
        raise ValueError("invalid or unresolvable schema") from error
    return {"valid": valid}
