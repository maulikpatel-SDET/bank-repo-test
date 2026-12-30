// Demo Bank: signs a login token. STEP 2: ML-DSA-65 (needs Node.js 24 or later).
const crypto = require('crypto');

const { privateKey } = crypto.generateKeyPairSync('ml-dsa-65');

function signToken(token) {
  return crypto.sign(null, Buffer.from(token), privateKey);
}

console.log('token signed, bytes:', signToken('user=1').length);
