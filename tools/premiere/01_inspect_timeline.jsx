// Run via the Premiere MCP `execute_extendscript`. Reports where Video 1 ends, every Audio 1 clip (start/end, Premiere's
// media out-point vs decoded length -> padding check), and confirms the sequence frame rate (ticks per frame).
// 254016000000 ticks = 1 s. 25 fps -> 10160640000 ticks/frame. ALWAYS place clips by ticks (frame-exact), never by seconds.
var seq = app.project.activeSequence;
var TPF = Number(seq.timebase);                       // ticks per frame (10160640000 at 25 fps)
var v = seq.videoTracks[0], au = [];
for (var c = 0; c < seq.audioTracks[0].clips.numItems; c++) {
  var x = seq.audioTracks[0].clips[c];
  au.push({ n: x.name.substr(0, 40), sF: x.start.ticks / TPF, eF: x.end.ticks / TPF, s: x.start.seconds, e: x.end.seconds,
            mediaOut: x.projectItem.getOutPoint().seconds, speed: x.getSpeed() });
}
JSON.stringify({ fps: 254016000000 / TPF, v1Clips: v.clips.numItems,
                 v1EndFrame: v.clips.numItems ? v.clips[v.clips.numItems - 1].end.ticks / TPF : 0, audio1: au });
