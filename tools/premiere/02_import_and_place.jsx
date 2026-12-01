// Import rendered scene clips into a bin and overwrite them onto Video 1 at exact frames, then verify zero gaps.
// Edit BIN, DIR, NAMES, REL (start frame of each clip inside the part, from cut_scenes.py) and PART_START (timeline frame).
var BIN = "Part 2";
var DIR = "C:\\Users\\PC\\Downloads\\Proton\\Rendered_Scenes\\Part2\\";
var NAMES = ["P2_S1_MailIntro", "P2_S2_EasySwitch", "P2_S3_MailPrivacy"];
var REL = [0, 383, 651];
var PART_START = 2951;                                   // = previous part's last frame (Video 1 end)

var seq = app.project.activeSequence, r = app.project.rootItem, TPF = Number(seq.timebase);
function bin(n) { for (var i = 0; i < r.children.numItems; i++) if (r.children[i].name == n) return r.children[i]; return r.createBin(n); }
function find(b, n) { for (var j = 0; j < b.children.numItems; j++) if (b.children[j].name == n) return b.children[j]; return null; }
var b = bin(BIN), files = [];
for (var k = 0; k < NAMES.length; k++) if (!find(b, NAMES[k] + ".mp4")) files.push(DIR + NAMES[k] + ".mp4");
if (files.length) app.project.importFiles(files, true, b, false);
var vt = seq.videoTracks[0], miss = [];
for (var k = 0; k < NAMES.length; k++) {
  var it = find(b, NAMES[k] + ".mp4"); if (!it) { miss.push(NAMES[k]); continue; }
  var t = new Time(); t.ticks = String((PART_START + REL[k]) * TPF); vt.overwriteClip(it, t);
}
var gaps = []; if (vt.clips[0].start.ticks != 0) gaps.push("start");
for (var c = 1; c < vt.clips.numItems; c++) if (vt.clips[c].start.ticks != vt.clips[c - 1].end.ticks) gaps.push(vt.clips[c].name);
var au = []; for (var a = 0; a < seq.audioTracks.numTracks; a++) au.push(seq.audioTracks[a].clips.numItems);
JSON.stringify({ miss: miss, v1Clips: vt.clips.numItems, v1EndFrame: vt.clips[vt.clips.numItems - 1].end.ticks / TPF, gaps: gaps, audioClipsPerTrack: au });
