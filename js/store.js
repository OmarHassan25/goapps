// Store links point to Google Play. On iPhone and iPad, open the App Store page instead.
document.addEventListener("click", function (e) {
  var a = e.target.closest && e.target.closest("a[data-ios]");
  var ios = /iPhone|iPad|iPod/.test(navigator.userAgent) || (/Macintosh/.test(navigator.userAgent) && navigator.maxTouchPoints > 1);
  if (a && ios) a.href = a.getAttribute("data-ios");
});

// Visitor totals: the page, the site it was opened from, and taps on our store buttons. No cookies, nothing kept about one person.
(function () {
  function send(m) {
    if (location.hostname !== "getgoapps.com") return;
    fetch("https://go.getgoapps.com/hit", { method: "POST", mode: "no-cors", credentials: "omit", keepalive: true, body: JSON.stringify(m) }).catch(function () {});
  }
  var from = "";
  try { from = new URL(document.referrer).hostname; } catch (e) {}
  send({ p: location.pathname, r: from });
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href]");
    var play = a && /[?&]id=([\w.]+)&(?:amp;)?referrer=/.exec(a.href), ios = a && /^https:\/\/apps\.apple\.com\/app\/id(\d+)$/.exec(a.href);
    if (play || ios) send({ p: location.pathname, s: play ? play[1] : "ios-" + ios[1] });
  });
})();
