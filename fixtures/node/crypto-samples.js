const crypto = require('node:crypto');

const key = crypto.randomBytes(32);
const nonce = crypto.randomBytes(12);
const plaintext = Buffer.from('CBOM fixture');

for (const cipher of [
  crypto.createCipheriv('aes-256-gcm', key, nonce),
  crypto.createCipheriv('chacha20-poly1305', key, nonce, { authTagLength: 16 }),
]) {
  cipher.update(plaintext);
  cipher.final();
  console.log(cipher.getAuthTag().length);
}
