from pathlib import Path
from playwright.sync_api import sync_playwright
root = Path(__file__).parent.resolve()
with sync_playwright() as pw:
    browser = pw.chromium.launch(channel='chrome')
    page = browser.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto((root/'index.html').as_uri())
    print(page.evaluate("""() => {
    const assert = ok => {if(!ok) throw Error('diagnostic invariant')}
    const draw = render
    render = ()=>{}
    try {
      for(let t=0;t<729;t++){
        start()
        let n=t
        for(let s=0;s<3;s++){
          choice=n%3; n=Math.floor(n/3)
          reason=n%3; n=Math.floor(n/3)
          check()
          assert(historyLog[s].answer===[0,1,2][s])
          if(s===0){
            let prev=pair.flat(),m=reason
            next()
            assert(pair.flat().filter((v,i)=>v!==prev[i]).length===1)
            if(m!==2)assert(solve(pair,m)===0)
          } else next()
        }
        assert(historyLog.length===3 && stage===3)
        assert(panel().includes('recognized')===(historyLog[2].choice===2 && historyLog[2].reason===2))
      }
      return '729 response paths OK'
    } finally {render=draw;start()}
    }"""))
    for width in [1280,360]:
        page.set_viewport_size({'width':width,'height':830})
        page.locator('header button').click()
        def capture(name):
            assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
            if width==1280:
                page.screenshot(path=root/(name+'.png'),full_page=True)
        capture('predict')
        for i in range(3):
            assert page.locator('.go').is_disabled()
            page.locator('.choices button').nth([0,0,2][i]).click()
            page.locator('.wide').nth([0,0,2][i]).click()
            page.locator('.go').click()
            assert page.locator('circle').count()==[40,68,48][i]
            if i==1: capture('reveal')
            page.locator('.go').click()
        for i,v in [(2,4),(3,4)]:
            page.locator('input').nth(i).fill(str(v))
        assert 'Solved' in page.locator('.note').inner_text()
        capture('record')
        print(width,'OK')
    assert not errors, errors
    browser.close()
