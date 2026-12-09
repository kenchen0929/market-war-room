#!/usr/bin/env python3
"""Optional local-browser checks. Reuses existing Playwright/browser; installs nothing."""

import argparse
import importlib.metadata
import json
import platform
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report', type=Path, default=Path(__file__).resolve().parents[1] / 'examples/offline-service-comparison/report.html')
    parser.add_argument('--output-dir', type=Path, default=Path(__file__).resolve().parents[1] / '.local/browser-checks')
    parser.add_argument('--browser-executable', type=Path)
    args = parser.parse_args()
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        parser.error('Existing Playwright is required for this optional check; nothing was installed.')
    report, output = args.report.resolve(), args.output_dir.resolve()
    if not report.is_file():
        parser.error('Report file does not exist.')
    output.mkdir(parents=True, exist_ok=True)
    results = {'report': report.name, 'os': platform.system(), 'python': platform.python_version(),
               'playwright': importlib.metadata.version('playwright'), 'checks': [], 'remote_requests': [], 'errors': []}
    def check(name, passed, detail=''):
        results['checks'].append({'name': name, 'passed': bool(passed), 'detail': detail})
    with sync_playwright() as p:
        options = {'headless': True}
        if args.browser_executable:
            options['executable_path'] = str(args.browser_executable.resolve())
        browser = p.chromium.launch(**options)
        results['browser'] = browser.version
        context = browser.new_context(offline=True, java_script_enabled=False)
        # Remote routes are denied even if offline is accidentally disabled later.
        def route_request(route):
            if route.request.url.startswith(('http:', 'https:', 'ws:', 'wss:')):
                results['remote_requests'].append(route.request.url)
                route.abort()
            else:
                route.continue_()
        context.route('**/*', route_request)
        page = context.new_page()
        page.on('pageerror', lambda error: results['errors'].append(str(error)))
        page.on('console', lambda message: results['errors'].append(message.text) if message.type == 'error' else None)
        for width, height in ((1440, 1000), (390, 844)):
            page.set_viewport_size({'width': width, 'height': height})
            page.goto(report.as_uri(), wait_until='load', timeout=15000)
            check(f'english-{width}', page.locator('html').get_attribute('lang') == 'en')
            check(f'readable-core-{width}', page.locator('h1').is_visible() and 'synthetic' in page.locator('body').inner_text().lower())
            check(f'no-whole-page-overflow-{width}', page.evaluate('document.documentElement.scrollWidth <= innerWidth'))
            check(f'no-active-content-{width}', page.locator('script, iframe, img, link[rel="stylesheet"], [onerror], [onload], a[href^="javascript:"]').count() == 0)
            broken = page.locator('a[href^="#"]').evaluate_all('(links) => links.map(a=>a.getAttribute("href").slice(1)).filter(id=>!document.getElementById(id))')
            check(f'anchors-resolve-{width}', not broken, str(broken))
            if width == 390:
                region = page.locator('.table-wrap').first
                region.focus()
                page.keyboard.press('ArrowRight')
                page.wait_for_timeout(150)
                check('narrow-table-keyboard-scroll', region.evaluate('(e)=>e.scrollLeft') > 0)
                region.evaluate('(e)=>e.scrollLeft=0')
            page.screenshot(path=str(output / f'report-{width}.png'), full_page=True)
            if width == 1440:
                page.screenshot(path=str(output / 'report-preview.png'))
        page.set_viewport_size({'width': 1440, 'height': 1000})
        page.goto(report.as_uri(), wait_until='load')
        contrasts = page.evaluate('''() => {
            const rgb = s => s.match(/[\\d.]+/g).slice(0,3).map(Number);
            const lum = s => rgb(s).map(v=>v/255).map(v=>v<=.04045?v/12.92:((v+.055)/1.055)**2.4).reduce((a,v,i)=>a+v*[.2126,.7152,.0722][i],0);
            return ['body','.sub','.eyebrow','a','th'].map(selector=>{
                const e=document.querySelector(selector); let p=e,bg='';
                while(p){bg=getComputedStyle(p).backgroundColor;if(bg!=='rgba(0, 0, 0, 0)'&&bg!=='transparent')break;p=p.parentElement;}
                const a=lum(getComputedStyle(e).color), b=lum(bg||'rgb(255,255,255)');
                return {selector,ratio:(Math.max(a,b)+.05)/(Math.min(a,b)+.05)};
            });
        }''')
        check('sampled-text-contrast', all(item['ratio'] >= 4.5 for item in contrasts), str(contrasts))
        page.keyboard.press('Tab')
        check('keyboard-link-focus', page.evaluate('document.activeElement.tagName') == 'A')
        focus_style = page.locator(':focus').evaluate('(e) => ({style:getComputedStyle(e).outlineStyle,width:getComputedStyle(e).outlineWidth})')
        check('visible-focus-style', focus_style['style'] != 'none' and focus_style['width'] != '0px', str(focus_style))
        page.keyboard.press('Enter')
        check('keyboard-anchor-activation', bool(page.url.split('#')[1:]))
        page.emulate_media(reduced_motion='reduce')
        check('reduced-motion', page.locator('html').evaluate('(e)=>getComputedStyle(e).scrollBehavior') == 'auto')
        page.emulate_media(media='print')
        check('print-navigation-hidden', page.locator('nav').evaluate('(e)=>getComputedStyle(e).display') == 'none')
        check('print-core-visible', page.locator('h1').is_visible() and page.locator('main').is_visible())
        page.pdf(path=str(output / 'report-print.pdf'), format='A4', print_background=True)
        check('print-pdf-created', (output / 'report-print.pdf').stat().st_size > 0)
        check('no-remote-request-observed', not results['remote_requests'])
        check('no-page-or-console-error-observed', not results['errors'])
        context.close()
        # A separate enabled-JavaScript load observes this synthetic report's actual DOM.
        # This is not a general sanitizer or arbitrary-HTML security sandbox.
        enabled = browser.new_context(offline=True, java_script_enabled=True)
        enabled.route('**/*', route_request)
        audit = enabled.new_page()
        dialogs = []
        def dismiss_dialog(dialog):
            dialogs.append(dialog.type)
            dialog.dismiss()
        audit.on('dialog', dismiss_dialog)
        audit.goto(report.as_uri(), wait_until='load', timeout=15000)
        check('javascript-enabled-no-source-execution-observed',
              not dialogs and 'MWR_PROBE_EXECUTED' not in audit.title()
              and audit.locator('script, [onerror], [onload], a[href^="javascript:"]').count() == 0)
        check('javascript-enabled-no-remote-request-observed', not results['remote_requests'])
        enabled.close()
        browser.close()
    (output / 'results.json').write_text(json.dumps(results, indent=2)+'\n')
    failed = [item['name'] for item in results['checks'] if not item['passed']]
    print(json.dumps({'passed': len(results['checks'])-len(failed), 'failed': failed, 'browser': results['browser']}))
    return 1 if failed else 0


if __name__ == '__main__':
    raise SystemExit(main())
