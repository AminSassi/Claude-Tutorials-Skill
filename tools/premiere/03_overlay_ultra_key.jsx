// Channel Subscribe card (green screen, full-frame, centred) on Video 3 at exact frames + Ultra Key, Motion untouched.
// LONG: twice (mid-video calm beat + outro "hit subscribe"); SHORT: once. 8.4 s = 210 frames at 25 fps.
// Step A (QE DOM adds the effect), step B (standard DOM sets the values). Run as one script.
// Bundled inside this repo's branding/ folder (replace <REPO> with your local Claude-Tutorials-Skill clone path):
//   - Centred full-frame card: <REPO>\\branding\\JustTheFix_Subscribe_Glass_GreenScreen.mp4  (KEY = [255, 0, 177, 62] / #00B13E)
//   - Bottom-right glass card: <REPO>\\branding\\JustTheFix_Subscribe_BottomRight_Animated.mp4 (KEY = [255, 0, 175, 61] / #00AF3D)
var SRC = "<REPO>\\branding\\JustTheFix_Subscribe_Glass_GreenScreen.mp4";
var BIN = "Subscribe Overlay";
var STARTS = [4930, 10312];          // timeline frames (Local AI tutorial); clip must end before the video end
var TRACK = 2;                       // Video 3
var KEY = [255, 0, 177, 62];         // alpha, r, g, b  (#00B13E, sampled from the file)
var TRANSPARENCY = 75, PEDESTAL = 45;

var seq = app.project.activeSequence, r = app.project.rootItem, TPF = Number(seq.timebase);
function bin(n) { for (var i = 0; i < r.children.numItems; i++) if (r.children[i].name == n) return r.children[i]; return r.createBin(n); }
var b = bin(BIN), it = null;
for (var j = 0; j < b.children.numItems; j++) if (b.children[j].getMediaPath() == SRC) it = b.children[j];
if (!it) { app.project.importFiles([SRC], true, b, false); it = b.children[b.children.numItems - 1]; }
var tr = seq.videoTracks[TRACK];
for (var k = 0; k < STARTS.length; k++) { var t = new Time(); t.ticks = String(STARTS[k] * TPF); tr.overwriteClip(it, t); }
// A: add Ultra Key with QE to every clip on the track that has no Ultra Key yet
app.enableQE(); var q = qe.project.getActiveSequence(), qt = q.getVideoTrackAt(TRACK), eff = qe.project.getVideoEffectByName("Ultra Key");
function hasUK(cl) { for (var k = 0; k < cl.components.numItems; k++) if (cl.components[k].displayName == "Ultra Key") return true; return false; }
var qi = 0;
for (var i = 0; i < qt.numItems; i++) { var x = qt.getItemAt(i); if (x && x.type == "Clip") { if (!hasUK(tr.clips[qi])) x.addVideoEffect(eff); qi++; } }
// B: set values
function prop(cp, n) { for (var p = 0; p < cp.properties.numItems; p++) if (cp.properties[p].displayName == n) return cp.properties[p]; return null; }
var out = [];
for (var c = 0; c < tr.clips.numItems; c++) {
  var cl = tr.clips[c], uk = null, mo = null;
  for (var k = 0; k < cl.components.numItems; k++) { if (cl.components[k].displayName == "Ultra Key") uk = cl.components[k]; if (cl.components[k].displayName == "Motion") mo = cl.components[k]; }
  prop(uk, "Key Color").setColorValue(KEY[0], KEY[1], KEY[2], KEY[3], true);
  prop(uk, "Transparency").setValue(TRANSPARENCY, true); prop(uk, "Pedestal").setValue(PEDESTAL, true);
  out.push({ startF: cl.start.ticks / TPF, endF: cl.end.ticks / TPF, key: prop(uk, "Key Color").getColorValue(),
             pos: prop(mo, "Position").getValue(), scale: prop(mo, "Scale").getValue() });
}
JSON.stringify(out);
