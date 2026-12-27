// Shared by the examples. A classic script, so the pages also work from file://.
(function () {
  const root = document.documentElement;
  const wanted = new URLSearchParams(location.search).get("theme");
  if (wanted === "light" || wanted === "dark") root.dataset.theme = wanted;

  const isDark = () =>
    root.dataset.theme
      ? root.dataset.theme === "dark"
      : matchMedia("(prefers-color-scheme: dark)").matches;

  const toggle = document.getElementById("theme");
  const label = () => (toggle.textContent = isDark() ? "Mode terang" : "Mode gelap");
  toggle.addEventListener("click", () => {
    root.dataset.theme = isDark() ? "light" : "dark";
    label();
  });
  label();
})();
