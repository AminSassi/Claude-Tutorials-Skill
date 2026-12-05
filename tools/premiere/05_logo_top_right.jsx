// Channel logo top-right for the WHOLE video (Step 0.5 - placed before any part). Video 2, Scale 15, Opacity 62 %,
// Position (0.963, 0.0685) normalised. If a logo clip already exists on the track, only stretch it to END_FRAME.
var SRC = "D:\\Work\\EDITS\\Ahmed Abida\\Assets\\JustTheFix_Subscribe_Glass\\JustTheFix_logo_circle.png";
var BIN = "Branding", TRACK = 1, END_FRAME = 10582;           // = last frame of the voiceover on Audio 1
var SCALE = 15, OPACITY = 62, POS = [0.96302086114883, 0.06851851940155];

var seq = app.project.activeSequence, r = app.project.rootItem, TPF = Number(seq.timebase);
function bin(n) { for (var i = 0; i < r.children.numItems; i++) if (r.children[i].name == n) return r.children[i]; return r.createBin(n); }
var b = bin(BIN), it = null;
for (var j = 0; j < b.children.numItems; j++) if (b.children[j].getMediaPath() == SRC) it = b.children[j];
if (!it) { app.project.importFiles([SRC], true, b, false); for (var j = 0; j < b.children.numItems; j++) if (b.children[j].getMediaPath() == SRC) it = b.children[j]; }
var tr = seq.videoTracks[TRACK], cl = null;
for (var c = 0; c < tr.clips.numItems; c++) if (tr.clips[c].projectItem && tr.clips[c].projectItem.getMediaPath() == SRC) cl = tr.clips[c];
if (!cl) { var t0 = new Time(); t0.ticks = "0"; tr.overwriteClip(it, t0); cl = tr.clips[0]; }
var e = new Time(); e.ticks = String(END_FRAME * TPF); cl.end = e;                     // stills stretch freely
function prop(cp, n) { for (var p = 0; p < cp.properties.numItems; p++) if (cp.properties[p].displayName == n) return cp.properties[p]; return null; }
for (var k = 0; k < cl.components.numItems; k++) {
  var cm = cl.components[k];
  if (cm.displayName == "Motion") { prop(cm, "Position").setValue(POS, true); prop(cm, "Scale").setValue(SCALE, true); }
  if (cm.displayName == "Opacity") prop(cm, "Opacity").setValue(OPACITY, true);
}
JSON.stringify({ logo: cl.name, startF: cl.start.ticks / TPF, endF: cl.end.ticks / TPF });
