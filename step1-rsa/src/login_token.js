// Demo Bank: signs a login token. STEP 1: ECDSA P-256.
const crypto = require('crypto');

const { privateKey } = crypto.generateKeyPairSync('ec', { namedCurve: 'prime256v1' });

function signToken(token) {
  return crypto.sign('sha256', Buffer.from(token), privateKey);
}

console.log('token signed, bytes:', signToken('user=1').length);
