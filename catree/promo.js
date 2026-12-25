// The trails of paw prints behind the page: two, one up each side. A cat
// walks each: its prints come one after the other from the foot of the
// window to its top, a step to one side then to the other, as the graph
// draws a branch. A print lasts as long as half the walk takes, so that
// the first ones go as the cat is halfway up, and the trail is never more
// than half the window long. At the top, another cat sets out from the
// foot, by another way and in another colour, while the last prints of
// the one before go. Asked for less motion, the trails are there and
// nothing walks.
(() => {
  const svg = document.querySelector(".trails");
  if (!svg) return;
  const colors = ["#cba6f7", "#74c7ec", "#fab387", "#a6e3a1", "#f5c2e7", "#89b4fa"];
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches || !("animate" in Element.prototype);
  const pace = 300, shown = 260, fade = 1200; // milliseconds: a step, a print coming, a print going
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
    // How long a print lasts: until the cat is half the window further.
    const life = prints.length / 2 * pace, all = shown + life + fade;
    prints.forEach((use, i) => {
      use.style.opacity = 0;
      const coming = use.animate(
        [{ opacity: 0 }, { opacity: full, offset: shown / all }, { opacity: full, offset: (shown + life) / all }, { opacity: 0 }],
        { duration: all, delay: i * pace });
      coming.onfinish = () => use.remove();
    });
    // At the top, the next sets out from the foot.
    timers.push(setTimeout(() => walk(side, at), prints.length * pace));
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

// Which download is the visitor's: it is the one filled.
(() => {
  const ua = navigator.userAgent, hint = (navigator.userAgentData && navigator.userAgentData.platform) || navigator.platform || "";
  const os = /Mac/i.test(hint) || /Macintosh/.test(ua) ? "mac" : /Win/i.test(hint) || /Windows/.test(ua) ? "win" : /Linux|X11/i.test(hint + ua) && !/Android/.test(ua) ? "linux" : "";
  document.querySelectorAll(`[data-os="${os}"]`).forEach(el => el.classList.add("mine"));
  // The list of the files for Linux closes on a click outside it, or on Esc.
  const lists = document.querySelectorAll(".get-more");
  document.addEventListener("click", e => lists.forEach(l => { if (!l.contains(e.target)) l.open = false; }));
  document.addEventListener("keydown", e => { if (e.key === "Escape") lists.forEach(l => { l.open = false; }); });
})();

// The demo: a still until the visitor presses play, so the page itself never contacts
// YouTube. Cmd- or Ctrl-click still opens the video on YouTube in a new tab.
document.querySelectorAll("a[data-embed]").forEach(a => a.addEventListener("click", e => {
  if (e.metaKey || e.ctrlKey || e.shiftKey || e.altKey || e.button) return;
  e.preventDefault();
  const player = Object.assign(document.createElement("iframe"), {
    src: a.dataset.embed, title: a.dataset.title, allowFullscreen: true,
    referrerPolicy: "strict-origin-when-cross-origin",
  });
  player.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share";
  a.replaceWith(player);
  player.focus();
}));
