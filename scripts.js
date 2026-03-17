const form = document.querySelector('#contactForm');
const statusText = document.querySelector('#formMessage');

if (form) {
  form.addEventListener('submit', async (event) => {
    event.preventDefault();
    statusText.textContent = 'Sending your request...';
    const formData = new FormData(form);
    try {
      const response = await fetch(form.action, {
        method: 'POST',
        body: formData,
        headers: {
          Accept: 'application/json',
        },
      });

      if (!response.ok) throw new Error('Network response was not ok');
      form.reset();
      statusText.textContent = 'Thanks! Our team will call you to confirm the appointment soon.';
    } catch (error) {
      statusText.textContent = 'Something went wrong. Please call +91 98199 47716 or WhatsApp us for immediate help.';
      console.error('Form submit error:', error);
    }
  });
}

document.querySelectorAll('.nav-toggle').forEach((toggle) => {
  toggle.addEventListener('click', () => {
    const nav = toggle.closest('.site-nav');
    const isOpen = nav.classList.toggle('open');
    toggle.setAttribute('aria-expanded', String(isOpen));
  });
});

// Mobile/tablet nav: close on outside click, link click, or Escape.
const navs = Array.from(document.querySelectorAll('.site-nav'));

function closeNav(nav) {
  nav.classList.remove('open');
  const toggle = nav.querySelector('.nav-toggle');
  if (toggle) toggle.setAttribute('aria-expanded', 'false');
}

navs.forEach((nav) => {
  const links = nav.querySelector('.nav-links');
  if (!links) return;

  links.querySelectorAll('a').forEach((link) => {
    link.addEventListener('click', () => closeNav(nav));
  });
});

document.addEventListener('click', (event) => {
  navs.forEach((nav) => {
    if (!nav.classList.contains('open')) return;
    if (nav.contains(event.target)) return;
    closeNav(nav);
  });
});

document.addEventListener('keydown', (event) => {
  if (event.key !== 'Escape') return;
  navs.forEach((nav) => closeNav(nav));
});

window.addEventListener('resize', () => {
  // If we snap back to desktop layout, ensure the dropdown state doesn't linger.
  if (window.innerWidth > 1024) navs.forEach((nav) => closeNav(nav));
});
