const {chromium} = require(process.env.HOME + '/workspace/live2d-studio/tools/node_modules/playwright-core');
const OUT = process.env.HOME + '/workspace/live2d-studio/kael-rig/';
(async () => {
  const b = await chromium.launch({
    executablePath: process.env.HOME + '/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell',
    args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader'],
  });
  const p = await b.newPage({viewport: {width: 1440, height: 1000}});
  p.on('pageerror', e => console.log('[pageerror]', String(e).slice(0, 300)));
  p.on('response', r => { if (r.status() >= 400) console.log('[http]', r.status(), r.url()); });
  await p.goto('http://127.0.0.1:5173/', {waitUntil: 'networkidle', timeout: 60000});
  await p.waitForTimeout(6000);
  const failed = await p.evaluate(() => document.body.innerText.includes('Failed to load model'));
  console.log('failedToLoad=', failed, 'title=', await p.title());
  await p.screenshot({path: OUT + 'studio-kael-neutro.png'});

  // Expressao + vogal pelos botoes do studio
  await p.getByRole('button', {name: 'Happy', exact: true}).click();
  await p.getByRole('button', {name: 'A', exact: true}).click();
  await p.waitForTimeout(1800);
  await p.screenshot({path: OUT + 'studio-kael-feliz-a.png'});

  // Volta ao neutro e inclina a cabeca + olhar pelos sliders
  await p.getByRole('button', {name: 'Neutral', exact: true}).click();
  await p.getByRole('button', {name: 'Rest', exact: true}).click();
  await p.waitForTimeout(800);
  const sliders = p.locator('input[type=range]');
  console.log('sliders=', await sliders.count());
  // ordem: Sensitivity, Head Gain, Expr Gain, Head Yaw, Head Pitch, Head Roll,
  // Left Eye Open, Right Eye Open, Left Eye Smile, Right Eye Smile, Gaze X, Gaze Y, Mouth Open...
  await sliders.nth(5).focus();
  for (let i = 0; i < 12; i++) await p.keyboard.press('ArrowRight');
  await sliders.nth(3).focus();
  for (let i = 0; i < 10; i++) await p.keyboard.press('ArrowRight');
  await sliders.nth(10).focus();
  for (let i = 0; i < 10; i++) await p.keyboard.press('ArrowRight');
  await p.waitForTimeout(1500);
  await p.screenshot({path: OUT + 'studio-kael-inclinado.png'});
  const vals = await p.evaluate(() =>
    [...document.querySelectorAll('input[type=range]')].map(s => s.value));
  console.log('sliderValues=', JSON.stringify(vals));
  await b.close();
  console.log('ok');
})().catch(e => { console.error(e); process.exit(1); });
