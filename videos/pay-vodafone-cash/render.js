// Renders each scene of video.html to its own MP4 (JPEG frames piped into ffmpeg), then joins them.
const { chromium } = require('playwright');
const { spawn, execFileSync } = require('child_process');
const fs = require('fs');
const FPS = 30;

function encodeScene(idx) {
  const tmp = `scene_${idx}.tmp.mp4`;
  const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', String(FPS), '-movflags', '+faststart', tmp],
    { stdio: ['pipe', 'inherit', 'inherit'] });
  const done = new Promise((res, rej) => ff.on('exit', code => code === 0 ? (fs.renameSync(tmp, `scene_${idx}.mp4`), res()) : rej(new Error('ffmpeg ' + code))));
  return { ff, done };
}

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file://' + process.cwd() + '/video.html');
  await p.evaluate(() => document.fonts.ready);
  const durs = await p.evaluate(() => window.sceneInfo());
  for (let i = 0; i < durs.length; i++) {
    const n = Math.round(durs[i] * FPS);
    const { ff, done } = encodeScene(i);
    for (let f = 0; f < n; f++) {
      await p.evaluate(([i, t]) => window.render(i, t), [i, f / FPS]);
      const buf = await p.screenshot({ type: 'jpeg', quality: 92 });
      if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    }
    ff.stdin.end();
    await done;
    console.log('scene', i, n, 'frames');
  }
  await b.close();
  fs.writeFileSync('list.txt', durs.map((_, i) => `file 'scene_${i}.mp4'`).join('\n') + '\n');
  execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-c', 'copy', 'joined.tmp.mp4']);
  // a silent stereo track, so every app that wants audio accepts the file
  execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-i', 'joined.tmp.mp4', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo',
    '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '64k', '-shortest', '-movflags', '+faststart', 'final.tmp.mp4']);
  fs.renameSync('final.tmp.mp4', 'final.mp4');
  console.log('done');
})().catch(e => { console.error(e); process.exit(1); });
