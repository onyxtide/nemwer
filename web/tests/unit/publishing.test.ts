import { execFileSync } from 'node:child_process';
import { chmodSync, existsSync, mkdtempSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { describe, expect, it } from 'vitest';
import { compare } from '../../scripts/live.mjs';

const SCRIPT = 'scripts/allow-publishing.sh';

/** Runs the script as Mario does, with a gcloud that only writes down what it is asked. What `there` names exists already. */
function run(there: string[], more = '') {
  const folder = mkdtempSync(join(tmpdir(), 'nemwer-'));
  const log = join(folder, 'log');
  writeFileSync(
    join(folder, 'gcloud'),
    `#!/usr/bin/env bash
printf '%s\\n' "$*" >> "${log}"
cat > /dev/null # as a real program can, it reads what is waiting for it
${more}
case "$*" in
  *describe*) case "$*" in ${there.map((name) => `*"${name}"*) exit 0 ;;`).join(' ')} *) exit 1 ;; esac ;;
esac
`,
  );
  chmodSync(join(folder, 'gcloud'), 0o755);
  let said = '';
  let failed = false;
  try {
    said = execFileSync('bash', [], { input: readFileSync(SCRIPT), env: { ...process.env, PATH: `${folder}:${process.env.PATH}`, NEMWER_WAIT: '0' }, encoding: 'utf8' });
  } catch (error) {
    failed = true;
    said = String((error as { stderr: string }).stderr);
  }
  return { said, failed, asked: existsSync(log) ? readFileSync(log, 'utf8').split('\n') : [] };
}

describe('the script that lets GitHub publish', () => {
  it('trusts only the website workflow on main, and never makes a key', () => {
    const { asked, failed } = run([]);
    expect(failed).toBe(false);
    const provider = asked.find((line) => line.includes('providers create-oidc'));
    expect(provider).toContain("assertion.repository_id == '1507763527'");
    expect(provider).toContain("assertion.ref == 'refs/heads/main'");
    expect(provider).toContain("assertion.workflow_ref == 'onyxtide/nemwer/.github/workflows/web.yml@refs/heads/main'");
    expect(asked.find((line) => line.includes('workloadIdentityUser'))).toContain('/attribute.repository_id/1507763527');
    expect(asked.join('\n')).not.toMatch(/keys create|roles\/(owner|editor)/);
  });

  it('can be run again, and then only brings the rule of trust up to date', () => {
    const { asked, failed } = run(['service-accounts describe', 'pools describe', 'providers describe']);
    expect(failed).toBe(false);
    expect(asked.filter((line) => / create(-oidc)? /.test(line))).toEqual([]);
    expect(asked.find((line) => line.includes('providers update-oidc'))).toContain('assertion.repository_id');
  });

  it('waits when Google does not know yet what was just switched on', () => {
    const { asked, failed } = run([], `case "$*" in *add-iam*) [ "$(grep -cF -- "$*" "$(dirname "$0")/log")" -ge 3 ] || exit 1 ;; esac`);
    expect(failed).toBe(false);
    expect(asked.filter((line) => line.includes('roles/firebasehosting.admin'))).toHaveLength(3);
  });

  it('stops and says why when the account is the wrong one', () => {
    const { asked, failed, said } = run([], 'exit 1');
    expect(failed).toBe(true);
    expect(said).toContain('owns the Firebase project nemwer');
    expect(asked.filter(Boolean)).toHaveLength(1);
  });

  it('names the same account and provider as the workflow', () => {
    const { said } = run([]);
    const workflow = readFileSync('../.github/workflows/web.yml', 'utf8');
    const [provider] = said.match(/projects\/\S+/) ?? [];
    const [account] = said.match(/\S+@nemwer\.iam\.gserviceaccount\.com/) ?? [];
    expect(workflow).toContain(`workload_identity_provider: ${provider}`);
    expect(workflow).toContain(`service_account: ${account}`);
  });
});

describe('the look at the published website', () => {
  const page = (text: string, headers: Record<string, string> = {}, status = 200) => ({ status, text, headers: new Headers({ 'cache-control': 'no-cache', ...headers }) });

  it('is content when the page is the one that was built', () => {
    expect(compare('/today', '<p>Today</p>', page('<p>Today</p>'))).toEqual([]);
  });

  it('says when an older page is still online', () => {
    expect(compare('/today', '<p>Today</p>', page('<p>Being built</p>'))).toEqual(['/today is not the page that was built']);
  });

  it('says when an address does not answer as it should', () => {
    expect(compare('/today', '<p>Today</p>', page('', {}, 404))).toEqual(['/today answers 404 instead of 200']);
    expect(compare('/nowhere', '<p>Lost</p>', page('<p>Lost</p>', {}, 404), 404)).toEqual([]);
  });

  it('wants files with a fingerprint in their name to stay in the browser, and pages not', () => {
    const lasting = { 'cache-control': 'public, max-age=31536000, immutable' };
    expect(compare('/assets/a-1.js', 'x', page('x', lasting))).toEqual([]);
    expect(compare('/assets/a-1.js', 'x', page('x'))).toEqual(['/assets/a-1.js may not stay in the browser: no-cache']);
    expect(compare('/today', 'x', page('x', lasting))).toEqual(['/today would stay in the browser: public, max-age=31536000, immutable']);
  });
});
