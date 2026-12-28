import assert from 'node:assert/strict'
import {createRequire} from 'node:module'
import {readFileSync, readdirSync} from 'node:fs'

const root = '/vcmi-ai/'
const docs = root + 'docs/'
const releases = 'https://github.com/ericmarcos/vcmi-ai/releases'
const release = (tag, files, day=1) => ({
  tag_name:tag, prerelease:tag.includes('preview'), published_at:'2026-02-0'+day,
  draft:false, assets:['SHA256SUMS', ...files.map(f=>'VCMI-AI-'+f)].map(name=>({name,size:1,state:'uploaded'}))
})

export async function testVcmi(browser, origin) {
  assert.deepEqual(readdirSync('dist'+root).sort(), ['docs','guide.css','guide.js','index.html'])
  const data = JSON.parse(readFileSync('vcmi-ai/options.json'))
  const page = await browser.newPage({permissions:['clipboard-read','clipboard-write']})
  const errors = []
  page.on('pageerror', e=>errors.push(e.message))
  let response = {json:[]}
  await page.route('https://api.github.com/**', route=>route.fulfill(response))
  await page.route('https://www.youtube-nocookie.com/**', route=>route.fulfill({body:'Video'}))
  for (const path of [root, docs]) {
    await page.goto(origin+path)
    assert.equal(await page.locator('h1').count(),1)
    for (const url of await page.locator('a').evaluateAll(links=>links.map(a=>a.href))) {
      const {pathname,hash} = new URL(url)
      if (!url.startsWith(origin+'/')) continue
      const target = await page.request.get(origin+pathname)
      assert(target.ok(),url)
      if (hash) assert((await target.text()).includes('id="'+hash.slice(1)+'"'),url)
    }
    await page.addScriptTag({path:createRequire(import.meta.url).resolve('axe-core/axe.min.js')})
    for (const width of [1440,1024,801,768,390,320]) {
      await page.setViewportSize({width,height:960})
      if (path===root) await page.locator('details').evaluateAll(list=>list.forEach(d=>d.open=true))
      assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),path+width)
      if (width===1440 || width===390) {
        const issues = await page.evaluate(async()=> (await axe.run()).violations.map(v=>[v.id,v.nodes.map(n=>n.target)]))
        assert.deepEqual(issues, [])
        if (process.env.VCMI_SCREENSHOTS)
          await page.screenshot({path:process.env.VCMI_SCREENSHOTS+'/'+(path===root?'landing':'guide')+width+'.png'})
      }
    }
    if (path===root) {
      assert(await page.locator('.button').evaluate(el=>getComputedStyle(el).color!==getComputedStyle(el).backgroundColor))
      assert.match(await page.locator('#status').innerText(),/No packaged builds/)
      await page.locator('pre button').nth(1).click()
      assert.equal(await page.evaluate(()=>navigator.clipboard.readText()),'codex login')
      assert.equal(await page.locator('iframe').count(),0)
      await page.locator('.video').press('Enter')
      assert.match(await page.locator('iframe').getAttribute('src'),/^https:\/\/www.youtube-nocookie.com\/embed\//)
    } else {
      assert.equal(await page.locator('dl>div').count(), data.settings.length+Object.keys(data.flags).length)
      assert.match(await page.locator('#ai-max-subscription-calls').innerText(),/200/)
      await page.fill('#filter','VCMI_AI_CALL_TIMEOUT_S')
      assert.equal(await page.locator('dl>div:visible').count(),1)
      assert.match(await page.locator('dl>div:visible').innerText(),/--ai-call-timeout/)
      await page.fill('#filter','no_such_option')
      assert.match(await page.locator('#count').innerText(),/No matches/)
    }
  }
  response = {json:[
    release('ai-v1.2.0-preview.2',['Windows-x64.zip','macOS-arm64.dmg'],5),
    release('ai-v1.0.0',['Windows-x64.zip']),
    release('ai-v1.1.0',['Windows-x64.zip'],2),
    {...release('ai-v1.3.0',['Linux-x64.AppImage']),draft:true},
    release('ai-v1.3.1/other',['Linux-arm64.AppImage']),
    {...release('ai-v1.3.2',['macOS-x64.dmg']),assets:[{name:'VCMI-AI-macOS-x64.dmg',size:1,state:'uploaded'}]},
  ]}
  await page.goto(origin+root)
  const links = page.locator('#packages a:first-child')
  await links.first().waitFor()
  assert.deepEqual(await links.evaluateAll(as=>as.map(a=>a.href)),[
    releases+'/download/ai-v1.2.0-preview.2/VCMI-AI-macOS-arm64.dmg',
    releases+'/download/ai-v1.1.0/VCMI-AI-Windows-x64.zip'])
  assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth))
  response = {status:403,body:''}
  await page.reload()
  await page.getByText(/Couldn’t load/).waitFor()
  assert.equal(await links.count(),0)
  assert.deepEqual(errors,[])
  await page.close()
  const plain = await browser.newPage({javaScriptEnabled:false})
  await plain.goto(origin+root)
  assert(await plain.locator('a[href="'+releases+'"]').isVisible())
  await plain.getByText('Claude with Claude Code').click()
  assert(await plain.getByText('winget install Anthropic.ClaudeCode').isVisible())
  await plain.goto(origin+docs)
  assert(await plain.locator('#ai-call-timeout').isVisible())
  await plain.close()
}
