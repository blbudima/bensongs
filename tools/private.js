// Keeps the genre rules encrypted in this public repo: rules/*.enc hold data/artists.tsv and data/overrides.tsv.
// AES-256-GCM with a key from PBKDF2-SHA256 (1,000,000 rounds) of BS_PASSWORD (the site password).
//   node tools/private.js decrypt rules/artists.tsv.enc > data/artists.tsv
//   node tools/private.js encrypt data/artists.tsv rules/artists.tsv.enc
const fs = require("fs"), crypto = require("crypto");
const ROUNDS = 1000000;
const pw = process.env.BS_PASSWORD;
if (!pw) { console.error("set BS_PASSWORD"); process.exit(1); }
const [cmd, a, b] = process.argv.slice(2);
const key = (salt) => crypto.pbkdf2Sync(pw, salt, ROUNDS, 32, "sha256");
if (cmd === "encrypt") {
  const plain = fs.readFileSync(a);
  if (/\.json$/i.test(a)) JSON.parse(plain); // a settings file must be valid JSON
  const salt = crypto.randomBytes(16), iv = crypto.randomBytes(12);
  const c = crypto.createCipheriv("aes-256-gcm", key(salt), iv);
  const body = Buffer.concat([c.update(plain), c.final()]);
  fs.writeFileSync(b, JSON.stringify({ v: 1, kdf: "pbkdf2-sha256", rounds: ROUNDS, salt: salt.toString("base64"), iv: iv.toString("base64"), tag: c.getAuthTag().toString("base64"), data: body.toString("base64") }) + "\n");
} else if (cmd === "decrypt") {
  const e = JSON.parse(fs.readFileSync(a, "utf8"));
  const d = crypto.createDecipheriv("aes-256-gcm", crypto.pbkdf2Sync(pw, Buffer.from(e.salt, "base64"), e.rounds, 32, "sha256"), Buffer.from(e.iv, "base64"));
  d.setAuthTag(Buffer.from(e.tag, "base64"));
  try { process.stdout.write(Buffer.concat([d.update(Buffer.from(e.data, "base64")), d.final()])); }
  catch (err) { console.error("wrong BS_PASSWORD (or the file was changed)"); process.exit(1); }
} else { console.error("usage: private.js encrypt|decrypt ..."); process.exit(1); }
