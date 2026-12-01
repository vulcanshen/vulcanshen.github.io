// The trails of paw prints behind the page: two, one up each side. A cat
// walks each: its prints come one after the other from the foot of the
// window to its top, a step to one side then to the other, as the graph
// draws a branch; the trail stays a moment, fades as it came, the first
// print first, and another cat comes,
// by another way and in another colour. Asked for less motion, the trails
// are there and nothing walks.
(() => {
  const svg = document.querySelector(".trails");
  if (!svg) return;
  const colors = ["#cba6f7", "#74c7ec", "#fab387", "#a6e3a1", "#f5c2e7", "#89b4fa"];
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches || !("animate" in Element.prototype);
  const pace = 300, shown = 260, stay = 2600, fade = 1500, rest = 900; // milliseconds
  let walks = 0, timers = [];

  // The prints of one walk up a side: where each falls, and how it is turned.
  const trail = (side, at) => {
    const w = window.innerWidth, h = window.innerHeight;
    const size = Math.max(22, Math.min(34, w / 44));
    const step = size * 2.1;
    const bend = Math.random() * 6, color = colors[(walks++ + side) % colors.length];
    const prints = [];
    for (let i = 0, n = Math.ceil(h / step) + 1; i < n; i++) {
      const y = h - i * step - size;
      // The way wanders a little, and each print falls left or right of it.
      const x = w * at + Math.sin(i * 0.55 + bend) * size * 1.4 + (i % 2 ? size * 0.45 : -size * 0.45);
      const turn = Math.cos(i * 0.55 + bend) * 16 + (i % 2 ? 8 : -8);
      const use = document.createElementNS("http://www.w3.org/2000/svg", "use");
      use.setAttribute("href", "#paw");
      use.setAttribute("width", size);
      use.setAttribute("height", size);
      use.setAttribute("x", x - size / 2);
      use.setAttribute("y", y - size / 2);
      use.setAttribute("transform", `rotate(${turn} ${x} ${y})`);
      use.setAttribute("fill", color);
      svg.appendChild(use);
      prints.push(use);
    }
    return prints;
  };

  const walk = (side, at) => {
    const prints = trail(side, at);
    if (still) return;
    const full = getComputedStyle(prints[0]).opacity; // as the stylesheet has it, fainter on a narrow window
    prints.forEach((use, i) => {
      use.style.opacity = 0;
      use.animate([{ opacity: 0 }, { opacity: full }], { duration: shown, delay: i * pace, fill: "forwards", easing: "ease-out" });
    });
    // They go as they came: the first made first, at the pace of the walk.
    const walked = prints.length * pace + shown;
    timers.push(setTimeout(() => {
      prints.forEach((use, i) => use.animate([{ opacity: full }, { opacity: 0 }], { duration: fade, delay: i * pace, fill: "forwards", easing: "ease-in" }));
    }, walked + stay));
    timers.push(setTimeout(() => {
      prints.forEach(use => use.remove());
      walk(side, at);
    }, walked + stay + prints.length * pace + fade + rest));
  };

  const start = () => {
    timers.forEach(clearTimeout);
    timers = [];
    svg.querySelectorAll("use").forEach(use => use.remove());
    walk(0, 0.06);
    // The other side sets out a little after, so that the two are not in step.
    if (still) walk(1, 0.94);
    else timers.push(setTimeout(() => walk(1, 0.94), 1700));
  };
  start();
  let again;
  window.addEventListener("resize", () => { clearTimeout(again); again = setTimeout(start, 200); });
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
