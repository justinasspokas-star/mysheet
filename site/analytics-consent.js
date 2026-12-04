(() => {
  "use strict";
  if (location.hostname !== "mysheetbloom.com") return;
  const id = "G-7H62GE1BN3";
  const key = "msb_analytics_consent_v1";
  let choice = null, started = false, panel;
  try { choice = localStorage.getItem(key); } catch (_) {}
  const disabled = "ga-disable-" + id;
  window[disabled] = true;
  const tools = new Set("addition-worksheet-generator subtraction-worksheet-generator multiplication-worksheet-generator division-worksheet-generator spelling-worksheet-generator handwriting-worksheet-generator reading-comprehension-generator word-search-generator vocabulary-worksheet-generator fill-in-the-blanks-generator name-tracing-generator counting-worksheets maze-generator connect-the-dots-worksheets color-by-number-worksheets telling-time-worksheet-generator fraction-worksheet-generator flashcard-generator reward-chart-printable chore-chart-printable daily-routine-chart-generator certificate-generator learning-pack-generator".split(" "));
  const grades = new Set("preschool pre-k kindergarten 1st-grade 2nd-grade 3rd-grade 4th-grade 5th-grade 6th-grade".split(" "));
  const categories = {"math-worksheet-generator":"math","reading-worksheet-generator":"reading","handwriting-worksheet-generator":"handwriting","spelling-worksheet-generator":"spelling","word-search-generator":"word_search","ai-worksheet-generator":"ai_preview","reading-comprehension-generator":"reading"};
  const route = path => path.replace(/index\.html$/, "").split("/").filter(Boolean)[0] || "";
  const tool = route(location.pathname);
  let used = false;
  function event(name, params) {
    if (!started || choice !== "adult-opt-in" || typeof window.gtag !== "function") return false;
    try { window.gtag("event",name,params); return true; } catch (_) { return false; }
  }
  window.msbTrack = function(action) {
    if (!tools.has(tool) || !["worksheet_generated","print_clicked","pdf_download"].includes(action)) return;
    if (event(action,{tool_type:tool,...(action==="pdf_download"?{download_type:"generated_pdf"}:{})}) && !used) {
      used = event("generator_used",{tool_type:tool});
    }
  };
  document.addEventListener("click", e => {
    const a = e.target instanceof Element && e.target.closest("a[href]");
    if (!a) return;
    const url = new URL(a.href,location.href);
    if (url.origin !== location.origin) return;
    const target = route(url.pathname);
    const grade = target.replace(/-worksheets$/, "");
    if (grades.has(grade)) event("grade_selected",{grade_level:grade});
    if (a.closest("#categories,.popular-grid") && Object.hasOwn(categories,target)) event("category_selected",{category_type:categories[target]});
    if (/\/sample-pack\.pdf$/.test(url.pathname) && grades.has(grade)) event("pdf_download",{grade_level:grade,download_type:"sample_pdf"});
  },true);
  function save(value) {
    choice = value;
    try { localStorage.setItem(key, value); } catch (_) {}
  }
  function start() {
    if (started || choice !== "adult-opt-in") return;
    started = true;
    window[disabled] = false;
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    const gtag = window.gtag;
    gtag("consent", "default", {analytics_storage:"denied",ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied"});
    gtag("consent", "update", {analytics_storage:"granted"});
    gtag("js", new Date());
    gtag("config", id, {
      allow_google_signals:false, allow_ad_personalization_signals:false,
      page_location:location.origin + location.pathname,
      page_referrer:document.referrer ? new URL(document.referrer).origin + "/" : "", send_page_view:true
    });
    const script = document.createElement("script");
    script.async = true;
    script.src = "https://www.googletagmanager.com/gtag/js?id=" + id;
    document.head.appendChild(script);
  }
  function reject() {
    save("denied");
    window[disabled] = true;
    if (started && window.gtag) window.gtag("consent","update",{analytics_storage:"denied",ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied"});
    for (const cookie of document.cookie.split(";")) {
      const name = cookie.split("=")[0].trim();
      if (/^_ga(?:_|$)/.test(name)) {
        for (const domain of ["", "; domain=mysheetbloom.com", "; domain=.mysheetbloom.com"]) {
          document.cookie = name + "=; Max-Age=0; path=/" + domain;
        }
      }
    }
    if (panel) panel.hidden = true;
    if (started) location.reload();
  }
  function setup() {
    const css = document.createElement("style");
    css.textContent = ".msb-privacy{position:fixed;bottom:16px;left:16px;z-index:10000;width:min(410px,calc(100% - 32px));box-sizing:border-box;background:#fff;color:#203c35;border:1px solid #cfe4d8;border-radius:16px;padding:17px;box-shadow:0 6px 25px #123e2c22;font:14px/1.5 system-ui,sans-serif;text-align:left}.msb-privacy[hidden]{display:none!important}.msb-privacy p{margin:7px 0 12px;color:#203c35}.msb-privacy a{color:#17643e;text-decoration:underline}.msb-privacy-actions{display:flex;flex-wrap:wrap;gap:8px}.msb-privacy button,.msb-privacy-settings{font:600 13px/1.4 system-ui,sans-serif;border:1px solid #17643e;border-radius:9px;padding:9px 12px;background:white;color:#17643e;cursor:pointer}.msb-privacy-settings{margin:10px auto;display:block}@media print{.msb-privacy,.msb-privacy-settings{display:none!important}}";
    document.head.appendChild(css);
    panel = document.createElement("section");
    panel.className = "msb-privacy";
    panel.setAttribute("aria-label","Optional analytics");
    panel.hidden = choice !== null;
    panel.innerHTML = '<strong>Optional analytics for adults</strong><p>Parents and teachers: with your permission, we use Google Analytics cookies to understand how our website is used and improve it. No advertising personalization. If you are a child or do not want analytics, choose No thanks. All worksheets remain free to use. <a href="https://policies.google.com/privacy" target="_blank" rel="noopener noreferrer">Google privacy policy</a>.</p><div class="msb-privacy-actions"><button type="button" data-choice="yes">I am an adult — allow analytics</button><button type="button" data-choice="no">No thanks</button></div>';
    panel.querySelector('[data-choice="yes"]').addEventListener("click",()=>{save("adult-opt-in");panel.hidden=true;start();});
    panel.querySelector('[data-choice="no"]').addEventListener("click",reject);
    document.body.appendChild(panel);
    const settings = document.createElement("button");
    settings.type = "button";
    settings.className = "msb-privacy-settings";
    settings.textContent = "Cookie settings";
    settings.addEventListener("click",()=>{panel.hidden=false;panel.querySelector("button").focus();});
    (document.querySelector("footer") || document.body).appendChild(settings);
    if (choice === "adult-opt-in") start();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded",setup,{once:true});
  else setup();
})();
