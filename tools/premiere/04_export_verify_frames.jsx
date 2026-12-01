// Export verification PNGs straight from Premiere's timeline (proves what Premiere shows == the render).
// QE exportFramePNG appends ".png" itself -> do NOT add an extension. Files appear a few seconds later (async).
var DIR = "C:\\Users\\PC\\Downloads\\Proton\\Rendered_Scenes\\Part4\\verify\\";
var TIMES = [363.52, 372.0, 398.0, 430.5, 474.4, 248.5, 500.8];     // include frames while overlays are on screen
var seq = app.project.activeSequence; app.enableQE(); var q = qe.project.getActiveSequence(); new Folder(DIR).create();
var st = seq.getSettings(), n = 0;
for (var i = 0; i < TIMES.length; i++) {
  var t = new Time(); t.seconds = TIMES[i];
  try { q.exportFramePNG(t.getFormatted(st.videoFrameRate, st.videoDisplayFormat), DIR + "v_" + ("00" + i).slice(-2) + "_" + TIMES[i].toFixed(2) + "s"); n++; } catch (e) {}
}
JSON.stringify({ exported: n });
