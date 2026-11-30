// Progressive enhancement only: the page reads, links and prints without this script.
(() => {
  const nav = document.getElementById("toc");
  const toggle = document.querySelector(".runhead-toc");
  const current = document.querySelector(".runhead-current");
  const cover = document.querySelector(".cover");
  const links = nav ? [...nav.querySelectorAll("a[href^='#']")] : [];
  const byId = new Map(links.map((a) => [a.getAttribute("href").slice(1), a]));
  const tracked = [...byId.keys()].map((id) => document.getElementById(id)).filter(Boolean);
  document.documentElement.classList.add("js");

  // Section-aware running head and contents: the last tracked section whose heading has passed the header.
  let active = null;
  const setActive = (id) => {
    if (id === active) return;
    active = id;
    links.forEach((a) => a.removeAttribute("aria-current"));
    const a = id && byId.get(id);
    if (a) {
      a.setAttribute("aria-current", "location");
      current.textContent = a.dataset.short || a.textContent.trim();
      const box = nav.querySelector(".toc-scroll");
      if (box && nav.dataset.open !== "true") {
        const r = a.getBoundingClientRect(), b = box.getBoundingClientRect();
        if (r.top < b.top + 40 || r.bottom > b.bottom - 40) box.scrollTop += r.top - b.top - b.height / 3;
      }
    } else current.textContent = "";
  };
  const offset = () => (document.querySelector(".runhead")?.offsetHeight || 0) + 24;
  let ticking = false;
  const onScroll = () => {
    if (ticking) return;
    ticking = true;
    requestAnimationFrame(() => {
      ticking = false;
      const y = offset();
      let id = null;
      for (const s of tracked) {
        if (s.getBoundingClientRect().top - y <= 0) id = s.id; else break;
      }
      setActive(id);
      if (cover) document.body.classList.toggle("past-cover", cover.getBoundingClientRect().bottom < y);
    });
  };
  addEventListener("scroll", onScroll, { passive: true });
  addEventListener("resize", onScroll);
  onScroll();

  // Contents panel on narrow screens.
  const open = (state) => {
    nav.dataset.open = state ? "true" : "false";
    toggle.setAttribute("aria-expanded", String(state));
    document.body.classList.toggle("toc-open", state);
    if (state) (nav.querySelector("[aria-current]") || links[0])?.focus();
  };
  toggle?.addEventListener("click", () => open(nav.dataset.open !== "true"));
  nav?.addEventListener("click", (e) => { if (e.target.closest("a") && nav.dataset.open === "true") open(false); });
  addEventListener("keydown", (e) => {
    if (e.key === "Escape" && nav?.dataset.open === "true") { open(false); toggle.focus(); }
  });

  // The one authored moment: reach lines draw when their diagram enters view.
  const io = "IntersectionObserver" in window && new IntersectionObserver((entries) => {
    for (const e of entries) if (e.isIntersecting) { e.target.classList.add("is-drawn"); io.unobserve(e.target); }
  }, { threshold: 0.35 });
  document.querySelectorAll("[data-draw]").forEach((el) => io ? io.observe(el) : el.classList.add("is-drawn"));
})();
