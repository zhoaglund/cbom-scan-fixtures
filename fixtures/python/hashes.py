import hashlib
import hmac

data = b"CBOM fixture"
print(hashlib.md5(data, usedforsecurity=False).hexdigest())
print(hashlib.sha1(data, usedforsecurity=False).hexdigest())
print(hashlib.sha256(data).hexdigest())
print(hmac.new(b"public-test-value", data, hashlib.sha512).hexdigest())
