const assert = require('node:assert/strict');
const fs = require('node:fs');
const { chromium } = require('playwright');

const [file, origin = 'https://vedicscriptures.github.io'] = process.argv.slice(2);
const plan = JSON.parse(fs.readFileSync(file, 'utf8'));

async function checkResponse(page, path, expected) {
  const url = '/upanishads/' + (path ? path + '/' : '');
  for (let attempt = 1; attempt <= 3; attempt++) {
    try {
      await page.waitForFunction(url =>
        document.querySelector('#request-url')?.textContent === url &&
        document.querySelector('#request-status')?.textContent === '200 OK · application/json',
      url, { timeout: 12000 });
      assert.deepEqual(JSON.parse(await page.locator('#code').textContent()), expected);
      return;
    } catch (error) {
      if (attempt === 3) throw new Error('Playground mismatch at ' + url, { cause: error });
      await page.getByRole('button', { name: 'Run request' }).click();
    }
  }
}

async function main() {
  const browser = await chromium.launch({ executablePath: process.env.CHROME_BIN || undefined });
  try {
    const page = await browser.newPage();
    await page.goto(origin + '/?resource=upanishads#playground');
    await checkResponse(page, '', plan.catalog);
    for (const [path, expected] of Object.entries(plan.changed)) {
      const [work, number] = path.split('/');
      const level = number ? '2' : '1';
      if (await page.locator('#endpoint').inputValue() !== level) await page.selectOption('#endpoint', level);
      if (await page.locator('#param-1').inputValue() !== work) await page.selectOption('#param-1', work);
      if (number) await page.selectOption('#param-2', number);
      await checkResponse(page, path, expected);
    }
    // Removed passages disappear from the selector and their old public URLs return 404.
    if (plan.removed.length) {
      await page.selectOption('#endpoint', '2');
      const works = await page.locator('#param-1 option').evaluateAll(opts => opts.map(o => o.value));
      for (const path of plan.removed) {
        const [work, number] = path.split('/');
        if (works.includes(work)) {
          assert.ok(number, 'Removed work is still listed: ' + work);
          await page.selectOption('#param-1', work);
          assert.equal(await page.locator('#param-2 option').evaluateAll((opts, n) => opts.some(o => o.value === n), number), false);
        }
        const response = await page.request.get(origin + '/upanishads/' + path + '/');
        assert.equal(response.status(), 404, 'Removed URL: ' + path);
        await response.dispose();
      }
    }
    console.log('Live playground passed for the catalogue and all planned endpoints.');
  } finally {
    await browser.close();
  }
}

main().catch(error => { console.error(error); process.exitCode = 1; });
