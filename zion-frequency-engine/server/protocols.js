/* ZION FREQUENCY ENGINE · codificadores de protocolo sem dependências: OSC 1.0, Art-Net (ArtDMX) e MQTT 3.1.1 (CONNECT/PUBLISH). Puros e testáveis. */
const pad4 = (b) => Buffer.concat([b, Buffer.alloc((4 - (b.length % 4)) % 4)]);
const str = (s) => pad4(Buffer.concat([Buffer.from(s, 'utf8'), Buffer.from([0])]));
function encodeOSC(address, args = []) {
  let tags = ',', body = [];
  for (const a of args) { if (typeof a === 'string') { tags += 's'; body.push(str(a)); } else if (Number.isInteger(a)) { tags += 'i'; const b = Buffer.alloc(4); b.writeInt32BE(a); body.push(b); } else { tags += 'f'; const b = Buffer.alloc(4); b.writeFloatBE(a); body.push(b); } }
  return Buffer.concat([str(address), str(tags), ...body]);
}
function encodeArtDmx(universe, seq, data) {
  const len = data.length % 2 ? data.length + 1 : data.length, d = Buffer.alloc(len); Buffer.from(data).copy(d);
  const h = Buffer.alloc(18); h.write('Art-Net\0', 0, 'latin1'); h.writeUInt16LE(0x5000, 8); h.writeUInt16BE(14, 10); h[12] = seq & 255; h[13] = 0; h.writeUInt16LE(universe & 0x7fff, 14); h.writeUInt16BE(len, 16); return Buffer.concat([h, d]);
}
const utf = (s) => { const b = Buffer.from(s, 'utf8'), l = Buffer.alloc(2); l.writeUInt16BE(b.length); return Buffer.concat([l, b]); };
function remLen(n) { const out = []; do { let d = n % 128; n = Math.floor(n / 128); if (n > 0) d |= 128; out.push(d); } while (n > 0); return Buffer.from(out); }
function mqttConnect(clientId, keepAlive = 30) { const vh = Buffer.concat([utf('MQTT'), Buffer.from([4, 0x02]), Buffer.from([keepAlive >> 8, keepAlive & 255])]); const pl = utf(clientId); const rest = Buffer.concat([vh, pl]); return Buffer.concat([Buffer.from([0x10]), remLen(rest.length), rest]); }
function mqttPublish(topic, payload, retain = false) { const rest = Buffer.concat([utf(topic), Buffer.from(String(payload))]); return Buffer.concat([Buffer.from([0x30 | (retain ? 1 : 0)]), remLen(rest.length), rest]); }
module.exports = { encodeOSC, encodeArtDmx, mqttConnect, mqttPublish };
