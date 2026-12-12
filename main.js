const labels = document.body.dataset;
const menu = document.querySelector("#menu");
const menuLabel = menu.textContent;
const nav = document.querySelector("#nav");
function setMenu(open) {
  nav.classList.toggle("open", open);
  menu.setAttribute("aria-expanded", String(open));
  menu.textContent = open ? labels.close : menuLabel;
}
menu.addEventListener("click", () => setMenu(!nav.classList.contains("open")));
document.addEventListener("click", (event) => {
  if (event.target !== menu) setMenu(false);
  const link = event.target.closest('a[href="#contacto"]');
  if (!link) return;
  const interest = link.dataset.interest;
  document.querySelector("#interest").value =
    interest || document.querySelector("#interest").options[0].value;
  document.querySelector("#selection").textContent = interest
    ? labels.interestLabel + ": " + interest
    : "";
  const email = document.querySelector("#email");
  email.href =
    "mailto:" +
    email.textContent.trim() +
    (interest
      ? "?subject=" + encodeURIComponent(labels.subject + ": " + interest)
      : "");
});
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && nav.classList.contains("open")) {
    setMenu(false);
    menu.focus();
  }
});
document.addEventListener("focusin", (event) => {
  if (!event.target.closest("header")) setMenu(false);
});
document
  .querySelector("form")
  .addEventListener("submit", (event) => event.preventDefault());
