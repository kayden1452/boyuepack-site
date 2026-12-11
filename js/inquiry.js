// Inquiry context: reads ?p=<slug> from the URL so a quote request
// carries the exact product page it came from.
(function () {
  var NAMES = {
    "index": "Flexible Packaging",
    "products": "Custom Flexible Packaging Bags",
    "coffee-bags": "Custom Coffee Bags",
    "stand-up-pouches": "Stand Up Pouches",
    "spout-pouches": "Spout Pouches",
    "pet-food-bags": "Pet Food Bags",
    "retort-pouches": "Retort Pouches",
    "8-side-seal-bags": "Eight Side Seal Bags",
    "printed-roll-film": "Printed Roll Film",
    "flat-bottom-bags": "Flat Bottom Bags",
    "side-gusset-bags": "Side Gusset Bags",
    "baby-food-pouches": "Baby Food Pouches",
    "paper-plastic-bags": "Paper Plastic Bags",
    "custom-printed-packaging-bags": "Custom Printed Packaging Bags",
    "digital-printing-packaging": "Digital Printing Packaging",
    "gravure-printing-packaging": "Gravure Printing Packaging",
    "low-moq-custom-coffee-bags": "Low MOQ Coffee Bags",
    "short-run-flexible-packaging": "Short Run Flexible Packaging",
    "custom-printed-spout-pouches": "Printed Spout Pouches",
    "bakery-packaging": "Bakery Packaging Bags",
    "sauce-packaging": "Sauce Pouches",
    "snack-packaging": "Snack Packaging Bags",
    "tea-packaging": "Tea Packaging Bags",
    "nuts-dried-fruit-packaging": "Nut and Dried Fruit Packaging",
    "personal-care-packaging": "Personal Care Packaging",
    "coffee-bag-material-guide": "Coffee Bag Materials",
    "pouch-type-selection-guide": "Pouch Type Selection",
    "stand-up-vs-flat-bottom": "Stand Up vs Flat Bottom",
    "pet-food-packaging-barrier-guide": "Pet Food Barrier Guide",
    "retort-pouch-structure-guide": "Retort Pouch Structure",
    "custom-packaging-cost": "Packaging Cost",
    "manufacturing": "Manufacturing Capabilities",
    "about": "About BOYUE",
    "company-profile": "Company Profile",
    "quality": "Quality Control",
    "contact": "General Inquiry"
  };

  var params = new URLSearchParams(window.location.search);
  var slug = params.get("p");
  var form = document.querySelector('form[action^="https://formsubmit.co"]');

  // Confirmation after a successful submission (?sent=1)
  if (params.get("sent") === "1" && form) {
    var ok = document.createElement("div");
    ok.className = "notice";
    ok.style.borderColor = "#25a765";
    ok.innerHTML = "<strong>Inquiry received.</strong> Thank you — we will reply from manager@boyuepackaging.com within one business day (Qingdao time).";
    form.parentNode.insertBefore(ok, form);
  }

  if (!form || !slug || !NAMES[slug]) return;
  var product = NAMES[slug];

  // Subject line becomes specific, so replies can be sorted by product
  var subject = form.querySelector('input[name="_subject"]');
  if (subject) subject.value = "Inquiry: " + product;

  // Hidden field keeps the source page in the email body
  var hidden = document.createElement("input");
  hidden.type = "hidden";
  hidden.name = "product_page";
  hidden.value = slug;
  form.appendChild(hidden);

  var banner = document.createElement("div");
  banner.className = "notice";
  banner.innerHTML = "<strong>You are inquiring about: " + product + "</strong><br>" +
    "The details below are all we need — size, quantity and destination are enough for an indicative price.";
  form.parentNode.insertBefore(banner, form);

  var sizeField = document.getElementById("size");
  if (sizeField && sizeField.value === "") sizeField.focus();

  // Page-view of the pre-filled quote form: an intent signal, not a lead.
  // A lead is only counted after a successful submission (form.js).
  if (window.gtag) {
    window.gtag("event", "quote_form_view", { page_path: "/contact.html", product: product });
  }
})();
