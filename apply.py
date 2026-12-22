"""Apply the two pinned diffs to clean checkouts. No downloads or config changes."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
host = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd()
ui = host.parent / 'ds5-ui-m3e'
projects = [
    (host, root / 'UPSTREAM', root / 'sunshine.patch'),
    (ui, host / 'scripts/ci/foundation-ui.sha', root / 'foundation-ui.patch'),
]

for repo, pin, patch in projects:
    def git(*args):
        return subprocess.check_output(['git', *args], cwd=repo, text=True).strip()
    if git('rev-parse', 'HEAD') != pin.read_text().strip():
        sys.exit(f'Revisión incompatible en {repo}')
    if git('status', '--porcelain', '--untracked-files=no'):
        sys.exit(f'Hay cambios locales en {repo}')
    git('apply', '--check', str(patch))

for repo, _, patch in projects:
    subprocess.run(['git', 'apply', str(patch)], cwd=repo, check=True)
    subprocess.run(['git', 'diff', '--check'], cwd=repo, check=True)
    print(f'Aplicado {patch.name}')

def exclude(repo, file, *patterns):
    text = (repo / file).read_text(encoding='utf-8')
    for pattern in patterns:
        if pattern in text:
            sys.exit(f'Revisar {file} ({pattern})')

exclude(host, 'src/main.cpp', 'telemetry::start(', 'crash::start_uploader(', 'crash::run_test_switch(')
exclude(host, 'src/telemetry/telemetry.cpp', 'post_once(', 'make_shared<service_t>', 'consent_cache.usage.store', 'consent_cache.errors.store')
exclude(host, 'src/crash/crash_upload.cpp', 'curl_easy_perform(')
exclude(host, 'tools/sparxie-launch/Program.cs', 'CrashReport.')
exclude(host, 'src/confighttp/telemetry.cpp', 'server.resource["^/api/telemetry/events', 'server.resource["^/api/telemetry/identity')
exclude(host, 'src/sparxie/runtime.cpp', 'request_art_refresh();')
exclude(ui, 'src/vue/useAnnouncements.js', 'fetchAnnouncements(')
print('Controles de privacidad verificados')
