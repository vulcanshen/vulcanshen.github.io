// The trails of paw prints behind the page: two, one up each side, each
// print a step to one side then to the other, as the graph draws a branch.
(() => {
  const svg = document.querySelector(".trails");
  if (!svg) return;
  const colors = ["#cba6f7", "#74c7ec", "#fab387", "#a6e3a1"];
  const draw = () => {
    svg.querySelectorAll("use").forEach(u => u.remove());
    const w = window.innerWidth, h = window.innerHeight;
    const size = Math.max(22, Math.min(34, w / 44));
    const step = size * 2.1;
    [[0.06, 0], [0.94, 1]].forEach(([at, which]) => {
      const n = Math.ceil(h / step) + 1;
      for (let i = 0; i < n; i++) {
        const y = h - i * step - size;
        // The trail wanders a little, and each print falls left or right of it.
        const x = w * at + Math.sin(i * 0.55 + which * 2) * size * 1.4 + (i % 2 ? size * 0.45 : -size * 0.45);
        const turn = Math.cos(i * 0.55 + which * 2) * 16 + (i % 2 ? 8 : -8);
        const use = document.createElementNS("http://www.w3.org/2000/svg", "use");
        use.setAttribute("href", "#paw");
        use.setAttribute("width", size);
        use.setAttribute("height", size);
        use.setAttribute("x", x - size / 2);
        use.setAttribute("y", y - size / 2);
        use.setAttribute("transform", `rotate(${turn} ${x} ${y})`);
        use.setAttribute("fill", colors[(which * 2 + Math.floor(i / 9)) % colors.length]);
        svg.appendChild(use);
      }
    });
  };
  draw();
  let again;
  window.addEventListener("resize", () => { clearTimeout(again); again = setTimeout(draw, 150); });
})();

// What comes into view as the page is read.
(() => {
  const parts = document.querySelectorAll("main .kicker, main h2, main .intro, main .shot, main .steps li, main .grid li, main .card, .closing .cmds");
  if (!("IntersectionObserver" in window) || matchMedia("(prefers-reduced-motion: reduce)").matches) return;
  const seen = new IntersectionObserver(entries => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add("in"); seen.unobserve(e.target); } });
  }, { rootMargin: "0px 0px -8% 0px" });
  parts.forEach(p => { p.classList.add("reveal"); seen.observe(p); });
})();

// The buttons that copy a command.
document.querySelectorAll(".copy").forEach(button => {
  button.addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText(button.dataset.copy);
      button.classList.add("done");
      setTimeout(() => button.classList.remove("done"), 1600);
    } catch { /* no clipboard: the command is there to select */ }
  });
});
