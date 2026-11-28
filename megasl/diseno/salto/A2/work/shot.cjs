const { chromium } = require('/tmp/claude-0/-home-user-telegram-pantry-bot/4cb1a656-fbcb-52c7-b8ab-a23c9aae1301/scratchpad/mega-web/node_modules/playwright')
;(async () => {
  const [,, file, out, w, h, full, dsf] = process.argv
  let b
  try { b = await chromium.launch() } catch (e) { b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' }) }
  const ctx = await b.newContext({ viewport: { width: +w, height: +h }, deviceScaleFactor: +(dsf || 1) })
  const p = await ctx.newPage()
  p.on('console', m => console.log('console:', m.text()))
  await p.goto((file.startsWith('http') ? '' : 'file://') + file, { waitUntil: 'networkidle' })
  if (full === '1') { await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 400) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); } window.scrollTo(0, 0); }); }
  await p.waitForTimeout(2200)
  const sw = await p.evaluate(() => document.documentElement.scrollWidth)
  if (sw > +w) console.log('OVERFLOW', sw)
  await p.screenshot({ path: out, fullPage: full === '1' })
  await b.close()
})()
