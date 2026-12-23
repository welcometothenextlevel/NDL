/* Visitor statistics (Google Analytics 4): visits, plus taps on WhatsApp, call and email links.
   - Not loaded for European time zones (no consent banner is shown there), for crawlers, on other hosts,
     or for anyone who has opted out: open any page with ?stats=off (and ?stats=on to come back).
   - No advertising features. Only the kind of link and where it sits are sent, never a message or a name. */
(function () {
  "use strict";
  var ID = "G-YFEGG0PF2M";
  var q = new URLSearchParams(location.search).get("stats"), off = false, zone = "";
  try {
    if (q === "off") localStorage.setItem("ndl-stats", "off");
    if (q === "on") localStorage.removeItem("ndl-stats");
    off = localStorage.getItem("ndl-stats") === "off";
  } catch (e) {}
  try { zone = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (e) {}
  if (off || !/^(www\.)?nextdigitalevel\.com$/.test(location.hostname)) return;
  if (/^(Europe\/|Arctic\/|Atlantic\/(Reykjavik|Canary|Madeira|Azores|Faroe))/.test(zone)) return;
  if (navigator.globalPrivacyControl || /bot|crawl|spider|slurp|lighthouse|pagespeed|headless/i.test(navigator.userAgent)) return;

  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  gtag("consent", "default", { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied", analytics_storage: "granted" });
  gtag("js", new Date());
  gtag("config", ID, { allow_google_signals: false, allow_ad_personalization_signals: false });

  function load() {
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + ID;
    document.head.appendChild(s);
  }
  if (document.readyState === "complete") load(); else window.addEventListener("load", load);

  function place(a) {
    if (a.closest(".mobile-contact")) return "phone bar";
    if (a.closest(".drawer")) return "menu";
    if (a.closest("header")) return "header";
    if (a.closest("footer")) return "footer";
    if (a.closest(".cta-band")) return "closing section";
    if (a.closest(".page-hero, .hero, .hero2")) return "top of page";
    return "page body";
  }
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href]");
    if (!a) return;
    var h = a.getAttribute("href"), name = "";
    if (/^https:\/\/wa\.me\/61488894068/.test(h)) name = "whatsapp_click";
    else if (/^tel:/.test(h)) name = "phone_click";
    else if (/^mailto:/.test(h)) name = "email_click";
    if (name) gtag("event", name, { link_place: place(a), page_path: location.pathname, transport_type: "beacon" });
  }, true);
})();
