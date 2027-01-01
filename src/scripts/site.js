import LocomotiveScroll from "locomotive-scroll";
import { animate, inView } from "motion";
import "locomotive-scroll/dist/locomotive-scroll.css";

let locomotive;
let cleanups = [];

function mountExperience() {
  locomotive?.destroy();
  cleanups.forEach((cleanup) => cleanup());
  cleanups = [];

  locomotive = new LocomotiveScroll({
    lenisOptions: {
      lerp: 0.085,
      smoothWheel: true,
      syncTouch: false
    }
  });

  document.querySelectorAll("[data-reveal]").forEach((element) => {
    element.style.opacity = "0";
    element.style.transform = "translateY(24px)";
    const stop = inView(element, () => {
      animate(element, { opacity: 1, y: 0 }, {
        duration: 0.85,
        ease: [0.22, 1, 0.36, 1]
      });
      return () => {};
    }, { amount: 0.18 });
    cleanups.push(stop);
  });

  const toggle = document.querySelector(".menu-toggle");
  const nav = document.querySelector(".primary-nav");
  if (toggle && nav) {
    const handler = () => {
      const open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!open));
      nav.classList.toggle("is-open", !open);
    };
    toggle.addEventListener("click", handler);
    cleanups.push(() => toggle.removeEventListener("click", handler));
  }
}

document.addEventListener("astro:page-load", mountExperience);
document.addEventListener("astro:before-swap", () => {
  locomotive?.destroy();
  cleanups.forEach((cleanup) => cleanup());
});
mountExperience();
