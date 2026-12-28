import { testVcmi } from './test-vcmi.mjs'
import { chromium } from 'playwright'
import assert from 'node:assert/strict'
import { spawn } from 'node:child_process'
import { createRequire } from 'node:module'
import { readdirSync, readFileSync } from 'node:fs'
import { once } from 'node:events'

const folder = 'dist'
const posts = ['opus-vs-astra.html','transfer.html','open-weights.html','arena-pilot.html','evaluation.html','engine.html','vcmi.html','foundations.html']
const assets = ['arena-finishes.svg','arena-leaderboard.svg','arena-limits.svg','arena-spend.svg','arena-towns.svg','duel-army.svg','duel-battle.webp','duel-maps.svg','duel-tokens.svg','duel-turn.webp','open-actions.svg','open-finishes.svg','open-leaderboard.svg','open-mines.svg','share-heroes-bench.jpg','share-opus-vs-astra.jpg','transfer-gains.svg','vcmi-battle.png','vcmi-opponents.png']
const files = [...posts,'vcmi-ai','blog-assets','blog.html','index.html','style.css','tower.svg','traveler-loop.svg','traveler.svg','valley-loop.png','valley.png']
assert.deepEqual(readdirSync(folder).sort(), files.sort())
assert.deepEqual(readdirSync(folder+'/blog-assets').sort(), assets)
for (const file of [...posts,'blog.html','index.html']) {
  const html = readFileSync(folder+'/'+file,'utf8')
  const meta = name => html.match(new RegExp('<meta (?:property|name)="'+name+'" content="([^"]+)">'))?.[1]
  const image = file==='opus-vs-astra.html'?'share-opus-vs-astra.jpg':'share-heroes-bench.jpg'
  assert.equal(meta('og:image'),'https://heroesbench.com/blog-assets/'+image,file)
  assert.equal(meta('og:type'),posts.includes(file)?'article':'website',file)
  assert.equal(meta('og:description'),meta('description'),file)
  assert(html.includes('<title>'+meta('og:title')),file)
  assert(meta('og:image:alt') && meta('twitter:card')==='summary_large_image',file)
}
const server = spawn('python3',['-u','-m','http.server','0','--bind','127.0.0.1','--directory',folder],{stdio:['ignore','pipe','ignore']})
let browser
try {
  const [message] = await once(server.stdout,'data')
  const origin = 'http://127.0.0.1:'+message.toString().match(/port (\d+)/)[1]
  browser = await chromium.launch()
  for (const width of [1440,1191,960,768,390,320]) {
    const page = await browser.newPage({viewport:{width,height:900},reducedMotion:'reduce',hasTouch:width<941})
    const errors = []
    page.on('pageerror', e => errors.push(e.message))
    page.on('console', m => {if(m.type()==='error') errors.push(m.text())})
    page.on('response', r => {if(!r.ok()) errors.push(r.url())})
    const requests = new Set()
    await page.route('**/*', route => {
      const url = new URL(route.request().url())
      if (url.hostname === 'www.googletagmanager.com') return route.fulfill({status:200,contentType:'text/javascript',body:''})
      if (url.hostname === 'www.youtube-nocookie.com') return route.fulfill({status:200,contentType:'text/html',body:'<!doctype html><title>Video</title>'})
      requests.add(url.pathname)
      if (url.origin !== origin || !['/',...assets.map(f=>'/blog-assets/'+f),...files.map(f=>'/'+f)].includes(url.pathname)){
        errors.push(url.href)
        return route.abort()
      }
      return route.continue()
    })
    await page.goto(origin)
    assert.equal(await page.locator('h1').textContent(),'Heroes-Bench 0.2')
    assert.deepEqual(await page.locator('#new a').evaluateAll(as=>as.map(a=>a.getAttribute('href'))),['arena-pilot.html','open-weights.html','transfer.html'])
    assert.match(await page.locator('#new .caption').innerText(), /from 0\.1/)
    assert(await page.locator('.frontier').isVisible())
    assert.deepEqual(await page.locator('.frontier td').allTextContents(),[
      '117,546','70,103','99,415','5','9','9','14','18','18',
      'Day 19','Day 22','Day 19','Day 16','Day 16','Day 15','Day 20','Day 20','Missed'])
    assert.equal(await page.locator('.frontier i').count(),9)
    assert.deepEqual(await page.locator('.frontier i').evaluateAll(bars=>bars.map(b=>b.style.width)),
      ['94.04%','56.08%','79.53%','80%','44.44%','44.44%','100%','77.78%','77.78%'])
    const links = await page.locator('a').evaluateAll(as=>as.map(a=>a.getAttribute('href')))
    const repo = 'https://github.com/ericmarcos/heroes-bench'
    const contact = ['mailto:ericmarcos.p@gmail.com',repo,'https://github.com/ericmarcos',
      'https://www.linkedin.com/in/ericmarcospitarch/','https://x.com/ericmarcosp']
    assert.deepEqual(await page.locator('#contact a').evaluateAll(as=>as.map(a=>a.getAttribute('href'))),contact)
    assert.equal(await page.locator('.top-links .blog + a').getAttribute('href'),repo)
    assert.equal(await page.locator('footer a[href="'+repo+'"]').count(),1)
    for (const link of new Set(links)) {
      if (link.startsWith('#')) assert.equal(await page.locator(link).count(),1,link)
      else if (/^(https:|mailto:)/.test(link)) assert([...contact,'https://github.com/ericmarcos/vcmi-ai','https://github.com/vcmi/vcmi'].includes(link),link)
      else assert((await page.request.get(origin+'/'+link)).ok())
    }
    assert.equal(await page.locator('#analysis, a[download], #results a, #pilot > a').count(),0)
    const note = page.locator('#results > .caption')
    assert.match(await note.innerText(), /Harder settings exist/)
    assert(await note.evaluate(el=>parseFloat(getComputedStyle(el).fontSize)<=14))
    assert.equal(await page.locator('#pilot td').count(),24)
    assert.equal(await page.locator('.planned li').count(),18)
    assert.equal(await page.locator('.badge-built').count(),9)
    assert.equal(await page.locator('.badge-next').count(),6)
    assert.equal(await page.locator('.badge-later').count(),3)
    assert.equal(await page.locator('.planned :is(a,button,input,[tabindex],[onclick])').count(),0)
    assert.equal(await page.locator('header,nav,aside,body script,button').count(),0)
    assert.equal(await page.locator('.blog').count(),1)
    assert.equal(await page.locator('.case-study').count(),1)
    assert.equal(await page.locator('.subtitle').innerText(),'Testing how AI agents plan ahead, invest scarce resources and outplay rivals in new worlds')
    assert.deepEqual(await page.locator('.case-study .run small').allTextContents(),['Towns held on days 3 and 6 · 11 battle victories','Towns held on days 36 and 40 · 2 battle victories'])
    assert.deepEqual(await page.locator('.case-study .run i:first-child').evaluateAll(b=>b.map(e=>e.style.width)),['10%','66.667%'])
    assert.equal(await page.locator('.planned li').filter({hasText:'Active opponents'}).locator('.badge-next').count(),1)
    assert.equal(await page.locator('.intro img').count(),2)
    assert(await page.locator('.intro img').evaluateAll(images=>images.every(img=>img.complete && img.naturalWidth>0)))
    async function checkLayers() {
      const valley = await page.locator('.landscape picture:first-child img').boundingBox()
      const rider = await page.locator('.landscape .rider img').boundingBox()
      assert.deepEqual(rider, valley)
      if (width > 1100) assert.equal(valley.y, 0)
    }
    await checkLayers()
    assert(!requests.has('/valley-loop.png') && !requests.has('/traveler-loop.svg'))
    assert.equal(await page.locator('.landscape input').count(),0)
    if (width===1440 || width===1191 || width===390) {
      await page.emulateMedia({reducedMotion:'no-preference'})
      await page.waitForFunction(()=>document.querySelector('picture img').currentSrc.endsWith('/valley-loop.png')
        && document.querySelector('.rider img').currentSrc.endsWith('/traveler-loop.svg'))
      await checkLayers()
      const landscape = page.locator('.landscape')
      const first = await landscape.screenshot()
      await page.waitForTimeout(420)
      assert(!first.equals(await landscape.screenshot()))
      await page.emulateMedia({reducedMotion:'reduce'})
      await page.waitForFunction(()=>document.querySelector('picture img').currentSrc.endsWith('/valley.png')
        && document.querySelector('.rider img').currentSrc.endsWith('/traveler.svg'))
      await checkLayers()
      const still = await landscape.screenshot()
      await page.waitForTimeout(500)
      assert(still.equals(await landscape.screenshot()))
    }
    for (const summary of await page.locator('.subresults summary').all()) {
      await summary.focus()
      await page.keyboard.press('Enter')
    }
    assert(await page.locator('.totals').isVisible())
    assert.deepEqual(await page.locator('.score b').allTextContents(),['95.7','79.7','67.0'])
    assert.deepEqual(await page.locator('.score small').allTextContents(),['Medium reasoning','High reasoning','Medium reasoning'])
    assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
    const family = page.locator('.families summary').first()
    await family.focus()
    await page.keyboard.press('Enter')
    assert(await page.locator('.families ol').first().isVisible())
    await page.keyboard.press('Enter')
    await page.locator('a[href="#pilot"]').first().click()
    assert(page.url().endsWith('#pilot'))
    if (width===1440 || width===390) {
      await page.addScriptTag({path:createRequire(import.meta.url).resolve('axe-core/axe.min.js')})
      const violations = await page.evaluate(async()=> (await axe.run()).violations.map(v=>[v.id,v.nodes.map(n=>n.target)]))
      assert.deepEqual(violations,[])
    }
    if (width<941) await page.locator('.blog').tap()
    else {
      await page.locator('.blog').focus()
      await page.keyboard.press('Enter')
    }
    await page.waitForURL('**/blog.html')
    assert.equal(await page.locator('header,nav,aside,body script,button').count(),0)
    assert.equal(await page.locator('h1').textContent(),'Blog')
    const linksToPosts = page.locator('.entries a')
    assert.deepEqual(await linksToPosts.evaluateAll(as=>as.map(a=>a.getAttribute('href'))),posts)
    for (const [i,post] of posts.entries()) {
      const title = await linksToPosts.nth(i).innerText()
      await linksToPosts.nth(i).click()
      await page.waitForURL('**/'+post)
      assert.equal(await page.locator('h1').innerText(),title)
      assert.equal(await page.locator('article img').count(),post==='opus-vs-astra.html'?5:post==='transfer.html'?1:post==='open-weights.html'?4:post==='arena-pilot.html'?5:post==='vcmi.html'?2:0)
      if (post==='opus-vs-astra.html') {
        const video = page.locator('article iframe')
        assert.equal(await video.getAttribute('src'),'https://www.youtube-nocookie.com/embed/xss6v0l3UQk')
        assert(await video.getAttribute('title'))
      }
      if (post==='transfer.html') {
        assert.deepEqual(await page.locator('article tbody td:nth-child(4)').allTextContents(),['+5.7','+2.9','+1.9','+0.2'])
      }
      if (post==='open-weights.html') {
        const tables = page.locator('article table')
        assert.equal(await tables.count(),2)
        assert.deepEqual(await tables.first().locator('tbody td:last-child').allTextContents(),['45','12','6'])
        assert.deepEqual(await tables.last().locator('tbody td:last-child').allTextContents(),['$47.77','$5.80','$3.75'])
        assert.equal(await page.locator('article a[href="arena-pilot.html"]').count(),1)
      }
      if (post==='arena-pilot.html') {
        assert.equal(await page.locator('article table').count(),2)
        assert.deepEqual(await page.locator('article table').last().locator('tbody td:last-child').allTextContents(),['30','6','6'])
        assert.match(await page.locator('article').innerText(),/access and cost/)
      }
      for (const img of await page.locator('article img').all()) {
        await img.scrollIntoViewIfNeeded()
        await img.evaluate(el=>el.decode())
        assert(await img.getAttribute('alt'))
      }
      assert(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth),post)
      await page.locator('article > a').first().click()
      await page.waitForURL('**/blog.html')
    }
    await page.getByText('Read the frontier results').click()
    assert.equal(page.url(),origin+'/#results')
    assert.deepEqual(errors,[])
    console.log(width, [...requests].join(' '))
    await page.close()
  }
  await testVcmi(browser,origin)
  const staticPage = await browser.newPage({javaScriptEnabled:false,viewport:{width:375,height:800}})
  await staticPage.goto(origin)
  assert(await staticPage.locator('.frontier').isVisible())
  assert(await staticPage.locator('#roadmap').isVisible())
  assert(await staticPage.locator('#pilot table').isVisible())
  await staticPage.locator('.blog').click()
  assert.equal(await staticPage.locator('.entries a').count(),posts.length)
  console.log('No-script results and blog passed')
} finally {
  await browser?.close()
  server.kill()
}
