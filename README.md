# CBOM scan fixtures

Point your scanner at the repository or scan the `fixtures/` directory after cloning. Compare findings by path against the table. Scanners may report names differently, deduplicate the PEM and DER copies of the same certificate, or omit artifact types they do not support.

All fixtures are synthetic. The self-signed certificates and SSH key are public test artifacts. The corresponding private keys were discarded. The NGINX file uses placeholder paths and is for static scanning only. Legacy and insecure examples are included for detection testing.

| File under fixtures/ | Expected cryptographic evidence |
| --- | --- |
| python/hashes.py | MD5 and SHA-1 in non-security mode, SHA-256, SHA-512, HMAC-SHA-256 |
| python/cryptography_samples.py | AES-256-GCM, RSA-2048 with SHA-256 and PKCS#1 v1.5 signature padding |
| java/CryptoSamples.java | AES-GCM, AES-ECB with PKCS5Padding, SHA256withRSA, Ed25519 |
| csharp/CryptoSamples.cs | SHA-256, AES-256-CBC with PKCS7 padding, RSA-2048 with SHA-256 and PKCS#1 v1.5 signature padding |
| node/crypto-samples.js | AES-256-GCM, ChaCha20-Poly1305 |
| config/nginx-tls.conf | TLS 1.2 and 1.3, two ECDHE-RSA AES-GCM cipher suites configured for TLS 1.2 |
| certs/rsa-2048.pem | X.509, RSA 2048 public key, SHA-256 with RSA signature |
| certs/ecdsa-p256.pem | X.509, P-256 public key, ECDSA with SHA-256 signature |
| certs/ecdsa-p256.der | Same P-256 certificate in DER encoding |
| certs/ssh-ed25519.pub | OpenSSH Ed25519 public key |
| controls/plaintext.txt | No cryptography |

The Python fixtures can be scanned as source. Running `python/hashes.py` only requires Python 3.9 or newer. Running `python/cryptography_samples.py` also requires the `cryptography` package.
