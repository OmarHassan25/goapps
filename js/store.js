// Store links point to Google Play. On iPhone and iPad, open the App Store page instead.
document.addEventListener("click", function (e) {
  var a = e.target.closest && e.target.closest("a[data-ios]");
  var ios = /iPhone|iPad|iPod/.test(navigator.userAgent) || (/Macintosh/.test(navigator.userAgent) && navigator.maxTouchPoints > 1);
  if (a && ios) a.href = a.getAttribute("data-ios");
});
