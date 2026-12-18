// Locks the song page with a password (StatiCrypt 3.5.4), using our own lock screen (tools/lock.html).
// Usage: BS_PASSWORD=... node tools/encrypt.js build/index.html index.html .staticrypt.json
// Keep the salt in .staticrypt.json unchanged: a new salt logs everyone out.
const fs = require("fs");
const path = require("path");
const SR = path.join(__dirname, "node_modules/staticrypt");
const cryptoEngine = require(SR + "/lib/cryptoEngine.js");
const codec = require(SR + "/lib/codec.js");
const { buildStaticryptJS, genFile } = require(SR + "/cli/helpers.js");
const { encodeWithHashedPassword, decode } = codec.init(cryptoEngine);

(async () => {
  const [inFile, outFile, cfgFile] = process.argv.slice(2);
  const salt = JSON.parse(fs.readFileSync(cfgFile, "utf8")).salt;
  if (!/^[0-9a-f]{32}$/.test(salt)) throw new Error("bad salt in " + cfgFile);
  if (!process.env.BS_PASSWORD) throw new Error("set BS_PASSWORD");
  const key = await cryptoEngine.hashPassword(process.env.BS_PASSWORD, salt);
  const html = fs.readFileSync(inFile, "utf8");
  const msg = await encodeWithHashedPassword(html, key);
  const back = await decode(msg, key, salt); // make sure it opens again before writing
  if (!back.success || back.decoded !== html) throw new Error("round-trip check failed");
  genFile({
    is_remember_enabled: "true",
    js_staticrypt: buildStaticryptJS(),
    template_button: "Open the song list",
    template_color_primary: "",
    template_color_secondary: "",
    template_error: "That password didn't work. Check it and try again.",
    template_instructions: "The songs Benson has on his laptop. Type the password to see the list.",
    template_placeholder: "",
    template_remember: "Remember me on this device",
    template_title: "Benson's song list",
    template_toggle_show: "Show password",
    template_toggle_hide: "Hide password",
    staticrypt_config: {
      staticryptEncryptedMsgUniqueVariableName: msg,
      isRememberEnabled: true,
      rememberDurationInDays: 0,
      staticryptSaltUniqueVariableName: salt,
    },
  }, outFile, path.join(__dirname, "lock.html"));
})().catch((e) => { console.error(e.message); process.exit(1); });
