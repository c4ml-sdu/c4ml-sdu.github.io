(() => {
  "use strict";

  /* ---------------------------------------------------------------------
     Theme
     --------------------------------------------------------------------- */

  const root = document.documentElement;
  const themeButton = document.querySelector("[data-theme-toggle]");

  const setThemeLabel = () => {
    if (!themeButton) return;
    const dark = root.dataset.theme === "dark";
    themeButton.setAttribute("aria-pressed", String(dark));
    const label = dark ? "Switch to light mode" : "Switch to dark mode";
    themeButton.setAttribute("aria-label", label);
    themeButton.setAttribute("title", label);
  };

  const themeColor = document.querySelector("[data-theme-color]");
  const sduBrand = root.dataset.brand === "sdu";
  const syncThemeColor = () => {
    if (themeColor) {
      themeColor.content = root.dataset.theme === "dark"
        ? (sduBrand ? "#000000" : "#0e1420")
        : (sduBrand ? "#ffffff" : "#f8f9f5");
    }
  };

  setThemeLabel();
  syncThemeColor();

  if (themeButton) {
    themeButton.addEventListener("click", () => {
      const next = root.dataset.theme === "dark" ? "light" : "dark";
      root.dataset.theme = next;
      try {
        localStorage.setItem("c4ml-theme", next);
      } catch (error) {
        /* ignore */
      }
      setThemeLabel();
      syncThemeColor();
    });
  }

  /* ---------------------------------------------------------------------
     Mobile navigation
     --------------------------------------------------------------------- */

  const navToggle = document.querySelector(".nav-toggle");
  const siteNav = document.querySelector(".site-nav");

  const setNavOpen = (open) => {
    if (!siteNav || !navToggle) return;
    siteNav.classList.toggle("is-open", open);
    navToggle.setAttribute("aria-expanded", String(open));
    navToggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
  };

  if (navToggle) {
    navToggle.addEventListener("click", () => {
      setNavOpen(!siteNav.classList.contains("is-open"));
    });
  }

  document.querySelectorAll(".site-nav a").forEach((link) => {
    link.addEventListener("click", () => setNavOpen(false));
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape") setNavOpen(false);
  });

  /* ---------------------------------------------------------------------
     Header shadow on scroll
     --------------------------------------------------------------------- */

  const header = document.querySelector(".site-header");
  if (header) {
    const updateHeader = () => {
      header.classList.toggle("is-scrolled", window.scrollY > 12);
    };
    updateHeader();
    window.addEventListener("scroll", updateHeader, { passive: true });
  }

})();
