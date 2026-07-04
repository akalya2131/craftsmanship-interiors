const navToggle = document.querySelector("[data-nav-toggle]");
const nav = document.querySelector("[data-nav]");
const header = document.querySelector("[data-header]");

if (navToggle && nav) {
  navToggle.addEventListener("click", () => {
    const isOpen = nav.classList.toggle("open");
    document.body.classList.toggle("nav-open", isOpen);
    navToggle.setAttribute("aria-expanded", String(isOpen));
  });

  nav.querySelectorAll("a").forEach((link) => {
    link.addEventListener("click", () => {
      nav.classList.remove("open");
      document.body.classList.remove("nav-open");
      navToggle.setAttribute("aria-expanded", "false");
    });
  });
}

const updateHeader = () => {
  if (!header) return;
  header.classList.toggle("scrolled", window.scrollY > 24);
};

updateHeader();
window.addEventListener("scroll", updateHeader, { passive: true });

const revealItems = document.querySelectorAll(".reveal");

if ("IntersectionObserver" in window) {
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.15 }
  );

  revealItems.forEach((item) => observer.observe(item));
} else {
  revealItems.forEach((item) => item.classList.add("visible"));
}

const counters = document.querySelectorAll("[data-counter]");

const runCounter = (counter) => {
  const target = Number(counter.dataset.counter || 0);
  const duration = 1200;
  const startTime = performance.now();

  const tick = (now) => {
    const progress = Math.min((now - startTime) / duration, 1);
    counter.textContent = `${Math.floor(progress * target)}+`;
    if (progress < 1) requestAnimationFrame(tick);
  };

  requestAnimationFrame(tick);
};

if ("IntersectionObserver" in window && counters.length) {
  const counterObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          runCounter(entry.target);
          counterObserver.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.45 }
  );

  counters.forEach((counter) => counterObserver.observe(counter));
} else {
  counters.forEach(runCounter);
}

const filterButtons = document.querySelectorAll("[data-filter]");
const projectCards = document.querySelectorAll(".project-card");

filterButtons.forEach((button) => {
  button.addEventListener("click", () => {
    const selected = button.dataset.filter;
    filterButtons.forEach((item) => item.classList.toggle("active", item === button));
    projectCards.forEach((card) => {
      const shouldShow = selected === "All" || card.dataset.category === selected;
      card.classList.toggle("hidden", !shouldShow);
    });
  });
});

const lightbox = document.querySelector("[data-lightbox-modal]");
const lightboxImage = document.querySelector("[data-lightbox-image]");
const lightboxTitle = document.querySelector("[data-lightbox-title]");
const lightboxCopy = document.querySelector("[data-lightbox-copy]");
const lightboxClose = document.querySelector("[data-lightbox-close]");

const closeLightbox = () => {
  if (!lightbox) return;
  lightbox.classList.remove("open");
  lightbox.setAttribute("aria-hidden", "true");
};

document.querySelectorAll("[data-lightbox]").forEach((button) => {
  button.addEventListener("click", () => {
    if (!lightbox || !lightboxImage || !lightboxTitle || !lightboxCopy) return;
    lightboxImage.src = button.dataset.image;
    lightboxImage.alt = button.dataset.title;
    lightboxTitle.textContent = button.dataset.title;
    lightboxCopy.textContent = button.dataset.copy;
    lightbox.classList.add("open");
    lightbox.setAttribute("aria-hidden", "false");
  });
});

if (lightboxClose) lightboxClose.addEventListener("click", closeLightbox);
if (lightbox) {
  lightbox.addEventListener("click", (event) => {
    if (event.target === lightbox) closeLightbox();
  });
}
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape") closeLightbox();
});

const enquiryForm = document.querySelector("[data-enquiry-form]");
const formError = document.querySelector("[data-form-error]");

if (enquiryForm && formError) {
  enquiryForm.addEventListener("submit", (event) => {
    const formData = new FormData(enquiryForm);
    const name = String(formData.get("name") || "").trim();
    const phone = String(formData.get("phone") || "").trim();
    const email = String(formData.get("email") || "").trim();
    const service = String(formData.get("service") || "").trim();
    const emailOk = !email || /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email);
    const phoneOk = /^[0-9+\-\s()]{8,20}$/.test(phone);

    if (name.length < 2 || !phoneOk || !emailOk || !service) {
      event.preventDefault();
      formError.textContent = "Please enter a valid name, phone number, email, and project type.";
      formError.classList.add("show");
    }
  });
}

const leadPopup = document.querySelector("[data-lead-popup]");
const leadClose = document.querySelector("[data-lead-close]");

const openLeadPopup = () => {
  if (!leadPopup || sessionStorage.getItem("leadPopupClosed") === "1") return;
  leadPopup.classList.add("open");
  leadPopup.setAttribute("aria-hidden", "false");
};

const closeLeadPopup = () => {
  if (!leadPopup) return;
  leadPopup.classList.remove("open");
  leadPopup.setAttribute("aria-hidden", "true");
  sessionStorage.setItem("leadPopupClosed", "1");
};

window.addEventListener("load", () => {
  window.setTimeout(openLeadPopup, 9000);
});

if (leadClose) leadClose.addEventListener("click", closeLeadPopup);
if (leadPopup) {
  leadPopup.addEventListener("click", (event) => {
    if (event.target === leadPopup) closeLeadPopup();
  });
}
