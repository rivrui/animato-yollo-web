// ZIP sin compresión, para un conjunto pequeño de archivos con rutas ASCII.
function siteZip(files) {
  const parts = [],
    directory = [];
  let offset = 0,
    size = 0;
  function header(length, values) {
    const data = new DataView(new ArrayBuffer(length));
    for (const [position, value, bytes] of values) {
      if (bytes === 4) data.setUint32(position, value, true);
      else data.setUint16(position, value, true);
    }
    return data.buffer;
  }
  const table = Array.from({ length: 256 }, (_, v) => {
    for (let i = 0; i < 8; i++) v = (v >>> 1) ^ (v & 1 ? 0xedb88320 : 0);
    return v;
  });
  for (const [path, bytes] of files) {
    const name = new TextEncoder().encode(path);
    let crc = -1;
    for (const byte of bytes) crc = table[(crc ^ byte) & 255] ^ (crc >>> 8);
    const common = [
      [4, 20],
      [12, 33],
      [14, ~crc, 4],
      [18, bytes.length, 4],
      [22, bytes.length, 4],
      [26, name.length],
    ];
    parts.push(header(30, [[0, 0x04034b50, 4], ...common]), name, bytes);
    directory.push(
      header(46, [
        [0, 0x02014b50, 4],
        [4, 20],
        ...common.map(([i, ...v]) => [i + 2, ...v]),
        [42, offset, 4],
      ]),
      name,
    );
    offset += 30 + name.length + bytes.length;
    size += 46 + name.length;
  }
  const end = header(22, [
    [0, 0x06054b50, 4],
    [8, files.size],
    [10, files.size],
    [12, size, 4],
    [16, offset, 4],
  ]);
  return new Blob([...parts, ...directory, end], { type: "application/zip" });
}
