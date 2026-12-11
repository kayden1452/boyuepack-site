// Mobile menu toggle
const burger = document.querySelector('.burger');
const links = document.querySelector('.nav-links');
if (burger && links) {
  burger.addEventListener('click', () => links.classList.toggle('open'));
}

// Canonicalise the homepage URL: /index.html -> /
// GitHub Pages serves both paths with identical content; this keeps the
// address bar, analytics page paths and shared links on one canonical URL.
if (location.pathname === '/index.html') {
  history.replaceState(null, '', '/' + location.search + location.hash);
}
