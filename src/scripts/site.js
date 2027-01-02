import LocomotiveScroll from "locomotive-scroll";
import { animate, inView } from "motion";
import "locomotive-scroll/dist/locomotive-scroll.css";

let locomotive;
let cleanups = [];

function mountExperience() {
  locomotive?.destroy();
  cleanups.forEach((cleanup) => cleanup());
  cleanups = [];

  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!reduceMotion) {
    locomotive = new LocomotiveScroll({
      lenisOptions: {
        lerp: 0.09,
        smoothWheel: true,
        syncTouch: false,
        wheelMultiplier: 0.9
      }
    });
  }

  document.querySelectorAll("[data-reveal]").forEach((element) => {
    if (reduceMotion) return;
    element.style.opacity = "0";
    element.style.transform = "translateY(22px)";
    const stop = inView(element, () => {
      animate(element, { opacity: 1, y: 0 }, {
        duration: 0.78,
        ease: [0.22, 1, 0.36, 1]
      });
      return () => {};
    }, { amount: 0.12 });
    cleanups.push(stop);
  });

  const toggle = document.querySelector(".menu-toggle");
  const nav = document.querySelector(".primary-nav");
  if (toggle && nav) {
    const setMenu = (open) => {
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Fechar navegação" : "Abrir navegação");
      nav.classList.toggle("is-open", open);
      nav.setAttribute("aria-hidden", String(!open));
      nav.inert = !open;
      document.body.classList.toggle("menu-open", open);
      if (open) nav.querySelector("a")?.focus({ preventScroll: true });
    };
    const handler = () => setMenu(toggle.getAttribute("aria-expanded") !== "true");
    const onKeydown = (event) => {
      if (event.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        setMenu(false);
        toggle.focus();
      }
      if (event.key === "Tab" && toggle.getAttribute("aria-expanded") === "true") {
        const links = [...nav.querySelectorAll("a")];
        const first = links[0];
        const last = links[links.length - 1];
        if (event.shiftKey && document.activeElement === first) {
          event.preventDefault(); toggle.focus();
        } else if (!event.shiftKey && document.activeElement === toggle) {
          event.preventDefault(); first?.focus();
        } else if (!event.shiftKey && document.activeElement === last) {
          event.preventDefault(); toggle.focus();
        }
      }
    };
    const onOutsideClick = (event) => {
      if (!event.target.closest(".site-header") && !event.target.closest(".primary-nav")) setMenu(false);
    };
    toggle.addEventListener("click", handler);
    const onNavClick = (event) => { if (event.target.closest("a")) setMenu(false); };
    nav.addEventListener("click", onNavClick);
    document.addEventListener("keydown", onKeydown);
    document.addEventListener("click", onOutsideClick);
    cleanups.push(() => toggle.removeEventListener("click", handler));
    cleanups.push(() => document.removeEventListener("keydown", onKeydown));
    cleanups.push(() => document.removeEventListener("click", onOutsideClick));
    cleanups.push(() => nav.removeEventListener("click", onNavClick));
    setMenu(false);
  }

  const clock = document.querySelector("[data-clock]");
  const updateClock = () => {
    if (clock) clock.textContent = new Intl.DateTimeFormat("pt-BR", {
      hour: "2-digit", minute: "2-digit", second: "2-digit", hour12: false
    }).format(new Date());
  };
  updateClock();
  const interval = window.setInterval(updateClock, 1000);
  cleanups.push(() => window.clearInterval(interval));

  const progress = document.querySelector(".reading-progress");
  const updateProgress = () => {
    if (!progress) return;
    const max = document.documentElement.scrollHeight - window.innerHeight;
    const value = max > 0 ? window.scrollY / max : 0;
    progress.style.transform = `scaleX(${Math.max(0, Math.min(1, value))})`;
  };
  window.addEventListener("scroll", updateProgress, { passive: true });
  updateProgress();
  cleanups.push(() => window.removeEventListener("scroll", updateProgress));
}

document.addEventListener("astro:page-load", mountExperience);
document.addEventListener("astro:before-swap", () => {
  locomotive?.destroy();
  cleanups.forEach((cleanup) => cleanup());
});
mountExperience();
