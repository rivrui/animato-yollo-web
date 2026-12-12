const get = (id) => document.getElementById(id);
const statusLine = get("result");
const frame = document.querySelector("iframe");
const groups = new Map(),
  fields = [],
  replacements = new Map();
let selected,
  preview,
  busy = false;

async function read(path) {
  const response = await fetch(path, { cache: "no-store" });
  if (!response.ok) throw Error(path);
  return response;
}

function show(index, scroll = true) {
  selected = fields[index];
  get("sections").value = selected.group;
  get("items").replaceChildren(
    ...groups.get(selected.group).map((i) => new Option(fields[i].label, i)),
  );
  get("items").value = index;
  get("copy").hidden = selected.image;
  get("picture").hidden = !selected.image;
  get("file").value = "";
  if (selected.image) get("alt").value = selected.node.alt;
  else get("text").value = selected.node.data.trim().replace(/\s+/g, " ");
  preview.querySelector("[data-selected]")?.removeAttribute("data-selected");
  selected.el.setAttribute("data-selected", "");
  if (selected.el.closest("details"))
    selected.el.closest("details").open = true;
  if (scroll)
    selected.el.scrollIntoView({ block: "center", behavior: "instant" });
}

function update(value) {
  const { node, el } = selected;
  if (el.matches("h1") && node.nextSibling?.nodeName === "EM")
    value = value.trimEnd() + " ";
  node.data = value;
  if (el.matches("h3") && el.parentElement.querySelector("[data-interest]")) {
    const link = el.parentElement.querySelector("[data-interest]");
    const index = [...preview.querySelectorAll("[data-interest]")].indexOf(
      link,
    );
    link.dataset.interest = value.trim();
    preview.querySelector("#interest").options[index + 1].textContent =
      value.trim();
  }
  validate();
}

function validate() {
  const invalid = fields.some((f) => !f.image && !f.node.data.trim());
  const names = [...preview.querySelectorAll("[data-interest]")].map(
    (a) => a.dataset.interest,
  );
  const duplicate =
    new Set(names).size !== names.length ||
    names.includes(preview.querySelector("#interest").options[0].value);
  get("save").disabled = invalid || duplicate || busy;
  statusLine.textContent = invalid
    ? "Completa los textos vacíos."
    : duplicate
      ? "Usa nombres distintos para cada servicio o paquete."
      : "Cambios locales. Descarga el ZIP para conservarlos.";
}

async function load() {
  if (!["localhost", "127.0.0.1", "[::1]"].includes(location.hostname)) return;
  const html = await (await read("index.html")).text();
  const doc = new DOMParser().parseFromString(html, "text/html");
  doc.querySelector("script").remove();
  const css = doc.createElement("link");
  css.rel = "stylesheet";
  css.href = "seleccion.css";
  doc.head.append(css);
  await new Promise((resolve) => {
    frame.onload = resolve;
    frame.srcdoc = doc.documentElement.outerHTML;
  });
  preview = frame.contentDocument;
  function add(group, el, node, label, image = false) {
    if (!groups.has(group)) groups.set(group, []);
    groups.get(group).push(fields.length);
    fields.push({
      group,
      el,
      node,
      label,
      image,
      original: image ? node.getAttribute("src") : node.data,
      alt: node.alt,
    });
    el.setAttribute("data-edit", "");
  }
  for (const section of preview.querySelectorAll(
    "main section:not(#privacidad),footer",
  )) {
    const group = section.id || "pie";
    for (const el of section.querySelectorAll(
      "h1,em,h2,h3,p,summary,li,.art strong,.art span,.art img,.hero a",
    )) {
      if (
        el.closest("form,.preview") ||
        el.matches("#selection,.number,#portafolio > p:not(.eyebrow)")
      )
        continue;
      if (el.matches("img"))
        add(
          group,
          el.parentElement,
          el,
          "Imagen de " + el.parentElement.querySelector("strong").textContent,
          true,
        );
      else
        for (const node of el.childNodes) {
          if (node.nodeType === 3 && node.data.trim())
            add(
              group,
              el,
              node,
              node.data.trim().replace(/\s+/g, " ").slice(0, 55),
            );
        }
    }
  }
  const footer = preview.querySelector("footer");
  if (footer.firstChild.nodeType === 3)
    add("pie", footer, footer.firstChild, "Pie de página");
  for (const [key] of groups)
    get("sections").add(new Option(key[0].toUpperCase() + key.slice(1), key));
  get("sections").onchange = (e) => show(groups.get(e.target.value)[0]);
  get("items").onchange = (e) => show(Number(e.target.value));
  preview.addEventListener("click", (e) => {
    if (e.target.closest("a")) e.preventDefault();
    const el = e.target.closest("[data-edit]");
    if (!el) return;
    const point = preview.caretRangeFromPoint?.(
      e.clientX,
      e.clientY,
    )?.startContainer;
    const match =
      fields.find((f) => f.el === el && f.node === point) ||
      fields.find((f) => f.el === el);
    show(fields.indexOf(match), false);
  });
  get("text").oninput = (e) => update(e.target.value);
  get("alt").oninput = (e) => {
    selected.node.alt = e.target.value;
    validate();
  };
  get("reset").onclick = () => {
    if (selected.image) {
      if (selected.node.src.startsWith("blob:"))
        URL.revokeObjectURL(selected.node.src);
      replacements.delete(selected.original);
      selected.node.src = selected.original;
      selected.node.alt = selected.alt;
      validate();
    } else update(selected.original);
    show(fields.indexOf(selected), false);
  };
  get("file").onchange = replaceImage;
  get("save").onclick = download;
  show(0, false);
  validate();
}

async function replaceImage() {
  const field = selected,
    file = get("file").files[0];
  if (!file) return;
  if (
    file.size > 5000000 ||
    !["image/png", "image/jpeg", "image/webp"].includes(file.type)
  ) {
    statusLine.textContent = "Usa una imagen PNG, JPEG o WebP de hasta 5 MB.";
    return;
  }
  busy = true;
  get("file").disabled = get("reset").disabled = get("save").disabled = true;
  try {
    const img = await createImageBitmap(file);
    const canvas = document.createElement("canvas");
    const scale = Math.min(1, 1800 / Math.max(img.width, img.height));
    canvas.width = Math.max(1, Math.round(img.width * scale));
    canvas.height = Math.max(1, Math.round(img.height * scale));
    canvas.getContext("2d").drawImage(img, 0, 0, canvas.width, canvas.height);
    img.close();
    const blob = await new Promise((resolve) =>
      canvas.toBlob(resolve, "image/webp", 0.92),
    );
    if (blob?.type !== "image/webp") throw Error();
    replacements.set(field.original, new Uint8Array(await blob.arrayBuffer()));
    if (field.node.src.startsWith("blob:")) URL.revokeObjectURL(field.node.src);
    field.node.src = URL.createObjectURL(blob);
    busy = false;
    validate();
  } catch {
    busy = false;
    validate();
    statusLine.textContent =
      "No se pudo convertir la imagen. Prueba otro archivo en Chromium.";
  } finally {
    get("file").disabled = get("reset").disabled = false;
  }
}

async function download() {
  busy = true;
  get("save").disabled = true;
  try {
    const root = preview.documentElement.cloneNode(true);
    root.querySelector('[href="seleccion.css"]').remove();
    root.querySelectorAll("[data-edit]").forEach((el) => {
      el.removeAttribute("data-edit");
      el.removeAttribute("data-selected");
    });
    root.querySelectorAll("details").forEach((d) => (d.open = false));
    const paths = fields.filter((f) => f.image).map((f) => f.original);
    root
      .querySelectorAll(".art img")
      .forEach((img, i) => img.setAttribute("src", paths[i]));
    const script = preview.createElement("script");
    script.defer = true;
    script.src = "main.js";
    root.querySelector("head").append(script);
    const files = new Map(replacements);
    files.set(
      "index.html",
      new TextEncoder().encode("<!doctype html>\n" + root.outerHTML),
    );
    const assets = [
      "styles.css",
      "main.js",
      "assets/brand/favicon.png",
      "assets/pulso.webp",
      ...paths,
      ..."verde azul morado naranja turquesa oro rosa rojo gris gris-negro negro"
        .split(" ")
        .map((c) => "assets/brand/" + c + ".webp"),
    ];
    for (const path of assets)
      if (!files.has(path))
        files.set(path, new Uint8Array(await (await read(path)).arrayBuffer()));
    const a = document.createElement("a");
    a.href = URL.createObjectURL(siteZip(files));
    a.download = "animato-editado.zip";
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 30000);
    statusLine.textContent =
      "ZIP preparado. Para publicar los cambios se requiere GitHub.";
  } catch {
    statusLine.textContent =
      "No se pudo preparar el ZIP. Verifica los archivos del sitio.";
  } finally {
    busy = false;
    const message = statusLine.textContent;
    validate();
    if (!get("save").disabled) statusLine.textContent = message;
  }
}
load().catch(
  () =>
    (statusLine.textContent =
      "No se pudo cargar index.html. Revisa el servidor local."),
);
