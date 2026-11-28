const { chromium } = require('/tmp/claude-0/-home-user-telegram-pantry-bot/4cb1a656-fbcb-52c7-b8ab-a23c9aae1301/scratchpad/mega-web/node_modules/playwright')
;(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' })
  for (const [w,h] of [[1440,900],[390,844],[1280,720]]) {
    const p = await (await b.newContext({ viewport: { width: w, height: h } })).newPage()
    await p.goto('http://127.0.0.1:4472/index.html', { waitUntil: 'networkidle' }); await p.waitForTimeout(300)
    const r = await p.evaluate(() => ({ filete: Math.round(document.querySelector('.grupo ul').getBoundingClientRect().top), rotulo: Math.round(document.querySelector('.grupo h2').getBoundingClientRect().top), foto: Math.round(document.querySelector('.material .marco').getBoundingClientRect().height), boton: Math.round(document.querySelector('.entrada .boton').getBoundingClientRect().bottom) }))
    console.log(w + 'x' + h, JSON.stringify(r))
  }
  await b.close()
})()
