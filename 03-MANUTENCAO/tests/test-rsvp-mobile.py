"""Teste local de interface em Chromium (Python + playwright). Sem conexão ao Supabase."""
from pathlib import Path
import re
from playwright.sync_api import sync_playwright
import shutil
root=Path(__file__).resolve().parents[2]/'01-PUBLICAR-NO-GITHUB'
with sync_playwright() as p:
        executable=shutil.which('chromium') or shutil.which('google-chrome')
        browser=p.chromium.launch(executable_path=executable,args=['--no-sandbox'])
        page=browser.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True,device_scale_factor=3)
        page.route('**/*',lambda route: route.abort())
        html=(root/'index.html').read_text()
        html=re.sub(r'\A---\s*\n---\s*\n','',html)
        html=re.sub(r'<script src="(config\.js|rsvp\.js)\?v=\d+"></script>',lambda m:'<script>'+ (root/m[1]).read_text()+'</script>',html)
        html=re.sub(r'<link rel="stylesheet" href="rsvp.css\?v=\d+">',lambda m:'<style>'+(root/'rsvp.css').read_text()+'</style>',html)
        page.set_content(html)
        page.evaluate('''() => {
          const store={};Object.defineProperty(window,'localStorage',{value:{getItem:k=>store[k]||null,setItem:(k,v)=>store[k]=v}});
          const c=CONFIG.confirmacao; c.usarListaSupabase=true;c.eventoId='teste-local-2027';c.semLimiteAcompanhantes=true;
          const policy={permitirAcompanhantes:true,semLimiteAcompanhantes:true,maxAcompanhantes:3,coletarFaixaEtaria:true,exigirNomeAcompanhantes:true,exigirParentescoAcompanhantes:true};
          window.mockPolicy=policy;window.mockRegistro=null;window.mockRequests=[];
          window.fetch=async (_,opts)=>{const data=JSON.parse(opts.body);mockRequests.push(data);if(data.action==='registrar'||data.action==='alterar')window.mockRegistro={...mockRegistro,...data};return {ok:true,json:async()=>({politica:mockPolicy,registro:mockRegistro})};};
        }''')
        page.evaluate('PremiumRSVP.open()')
        page.locator('#rsvpName').fill('Titular Teste');page.locator('#rsvpAgeTitular').select_option('adulto')
        assert page.locator('#rsvpPeople').get_attribute('type')=='hidden'
        assert not page.locator('#rsvpPeople').is_visible()
        assert page.locator('#rsvpRemove').count()==0
        assert page.locator('#rsvpScrim').evaluate('(e)=>e.parentElement===document.body')
        assert page.locator('#rsvpName').evaluate('(e)=>getComputedStyle(e).fontSize')=='16px'
        width=page.locator('.rsvp-card').bounding_box()['width']
        page.set_viewport_size({'width':390,'height':430});page.wait_for_timeout(100)
        assert abs(width-page.locator('.rsvp-card').bounding_box()['width'])<1
        page.set_viewport_size({'width':390,'height':844})
        for i,(name,rel,age) in enumerate([('Ana Teste','Filha','crianca'),('Bruno Teste','Filho','adolescente'),('Clara Teste','Amiga','adulto')]):
            page.locator('#rsvpAdd').click()
            page.locator(f'#rsvpCompName{i}').fill(name);page.locator(f'#rsvpCompRel{i}').select_option(rel);page.locator(f'#rsvpAgeComp{i}').select_option(age)
        assert page.locator('.rsvp-companion').count()==3
        assert page.locator('#rsvpAdd').evaluate('(e)=>e.getBoundingClientRect().top>=document.querySelector("#rsvpCompanions").getBoundingClientRect().bottom')
        page.get_by_role('button',name='Remover acompanhante 2').click()
        assert page.locator('.rsvp-companion').count()==2
        assert page.locator('#rsvpCompName0').input_value()=='Ana Teste'
        assert page.locator('#rsvpCompName1').input_value()=='Clara Teste'
        assert page.locator('#rsvpAgeComp1').input_value()=='adulto'
        page.locator('#rsvpSave').click();page.locator('#rsvpSummary').wait_for(state='visible')
        assert page.evaluate('mockRegistro.pessoas')==3
        page.locator('#rsvpEdit').click();assert page.locator('#rsvpCompName1').input_value()=='Clara Teste'
        page.get_by_role('button',name='Remover acompanhante 1').click();page.locator('#rsvpSave').click();page.locator('#rsvpSummary').wait_for(state='visible')
        assert page.evaluate('mockRegistro.pessoas')==2
        assert page.evaluate('mockRegistro.acompanhantes[0].nome')=='Clara Teste'
        page.locator('#rsvpClose').click();page.evaluate('mockRegistro=null; mockPolicy.semLimiteAcompanhantes=false; PremiumRSVP.open()');page.locator('#rsvpForm').wait_for(state='visible')
        assert page.locator('#rsvpPeople').is_visible() and not page.locator('#rsvpAdd').is_visible()
        assert page.locator('#rsvpPeople option').count()==4
        page.locator('#rsvpPeople').select_option('3');assert page.locator('.rsvp-companion').count()==3
        browser.close()
        print('OK: Chromium móvel simulado, modal mantém largura, fonte 16px, botão abaixo, exclusão intermediária, dados preservados, envio/edição simulados, modo fixo preservado.')
