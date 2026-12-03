"""Calls that the type stubs must accept, with the types they must infer.

Not a pytest module: CI checks it with mypy (see .github/workflows/test.yml).
"""
from array import array
from pathlib import Path

from typing import Literal

from typing_extensions import assert_type

from fastconstmap import NOT_FOUND, ConstMap, PairedVerifiedConstMap, VerifiedConstMap

str_keys: dict[str, int] = {"a": 1, "b": 2}
bytes_keys: dict[bytes, int] = {b"a": 1}
m = VerifiedConstMap(str_keys)
c = ConstMap(bytes_keys, hash="xxh3")
p = PairedVerifiedConstMap(mapping=str_keys)

assert_type(c["a"], int)
assert_type(c.get("a"), int)
assert_type(m.get("a"), "int | None")
assert_type(m.get("a", 0), int)
assert_type(m.get("a", "missing"), "int | str")
assert_type(p.get_many(["a", "b"]), "list[int | None]")
assert_type(p.get_many(["a"], default=0), list[int])
assert_type("a" in m, bool)
assert_type(m.hash, 'Literal["xxh64", "xxh3"]')

out = array("Q", [0, 0])  # any writable buffer
assert_type(m.get_many_into(["a", "b"], out), int)
assert out[0] != NOT_FOUND

buffer = bytearray(m.serialized_size())
m.write_into(buffer)
assert_type(VerifiedConstMap.from_buffer(buffer), VerifiedConstMap)
assert_type(VerifiedConstMap.from_bytes(array("B", m.to_bytes())), VerifiedConstMap)


class Sub(VerifiedConstMap):
    pass


assert_type(Sub.from_bytes(m.to_bytes()), Sub)
m.save(Path("map.vmap"))
