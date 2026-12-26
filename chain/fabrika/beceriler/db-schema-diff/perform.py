def _fields(value, keys):
    if not isinstance(value, dict) or set(value) != set(keys):
        raise ValueError("unexpected fields")


def _array(value, maximum, minimum=0):
    if not isinstance(value, list) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid array")
    return value


def _string(value, maximum, minimum=0):
    if not isinstance(value, str) or not minimum <= len(value) <= maximum:
        raise ValueError("invalid string")
    return value


def _schema(value):
    tables = {}
    for record in _array(value, 100):
        _fields(record, ("table", "columns"))
        table = _string(record["table"], 64, 1)
        columns = [_string(column, 64, 1) for column in _array(record["columns"], 100)]
        if table in tables or len(set(columns)) != len(columns):
            raise ValueError("duplicate table or column")
        tables[table] = set(columns)
    return tables


def perform(request):
    _fields(request, ("old", "new"))
    old, new = _schema(request["old"]), _schema(request["new"])
    changed = [{"table": table, "added": sorted(new[table] - old[table]),
                "removed": sorted(old[table] - new[table])}
               for table in sorted(old.keys() & new.keys()) if old[table] != new[table]]
    return {"added_tables": sorted(new.keys() - old.keys()),
            "removed_tables": sorted(old.keys() - new.keys()), "changed": changed}
