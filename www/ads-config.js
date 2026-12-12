// AdMob banner settings. Leave bannerId empty to ship without ads.
// Put the banner ad unit ID from the AdMob console here (ca-app-pub-XXXXXXXX/YYYYYYYY).
// The AdMob app ID is set in scripts/configure-android.mjs (the ADMOB_APP_ID repository variable overrides it).
// testing: true shows only Google's test ads (for closed tests). Production builds need false.
// For now this is Google's sample banner unit, so builds show test ads until Lucky Board's own IDs are filled in.
window.AD_CONFIG = {
  bannerId: 'ca-app-pub-3940256099942544/9214589741',
  testing: true
};
