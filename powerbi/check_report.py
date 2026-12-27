import json, pathlib, urllib.request
from functools import lru_cache
from jsonschema.validators import validator_for
from referencing import Registry, Resource
from referencing.jsonschema import DRAFT7

@lru_cache(None)
def retrieve(uri):
    prefix = "https://developer.microsoft.com/json-schemas/"
    assert uri.startswith(prefix), uri
    url = "https://raw.githubusercontent.com/microsoft/json-schemas/main/" + uri[len(prefix):]
    with urllib.request.urlopen(url,timeout=25) as response:
        schema = json.load(response)
    return Resource.from_contents(schema, default_specification=DRAFT7)

registry = Registry(retrieve=retrieve)
for p in pathlib.Path("powerbi").rglob("*"):
    if p.suffix not in {".pbir", ".pbism", ".json", ".bim", ".pbip"}:
        continue
    obj=json.loads(p.read_text(encoding="utf8"))
    if "$schema" in obj:
        uri=obj["$schema"]
        schema=retrieve(uri).contents
        schema.setdefault("$id",uri)
        validator_for(schema)(schema,registry=registry).validate(obj)
    print("Checked",p)
