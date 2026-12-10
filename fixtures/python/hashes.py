import hashlib
import hmac

data = b"CBOM fixture"

# The legacy digests are examples for scanner detection.
print(hashlib.md5(data, usedforsecurity=False).hexdigest())
print(hashlib.sha1(data, usedforsecurity=False).hexdigest())
print(hashlib.sha256(data).hexdigest())
print(hashlib.new("sha512", data).hexdigest())
print(hmac.new(b"public-fixture-key", data, digestmod="sha256").hexdigest())
