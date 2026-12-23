"""Apply the three pinned diffs to clean checkouts. No downloads or config changes."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent
host = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path.cwd()
ui = host.parent / 'ds5-ui-m3e'
panel = host.parent / 'foundation-panel'
panel_pin = subprocess.check_output(
    ['git', 'rev-parse', 'HEAD:src_assets/common/sunshine-control-panel'],
    cwd=host, text=True).strip()
ui_pin = (host / 'scripts/ci/foundation-ui.sha').read_text().strip()
if ui_pin not in (panel / 'package.json').read_text(encoding='utf-8'):
    sys.exit('El panel requiere otra versión de foundation-ui')
projects = [
    (host, (root / 'UPSTREAM').read_text().strip(), root / 'sunshine.patch'),
    (panel, panel_pin, root / 'desktop.patch'),
    (ui, ui_pin, root / 'foundation-ui.patch'),
]

for repo, pin, patch in projects:
    def git(*args):
        return subprocess.check_output(['git', *args], cwd=repo, text=True).strip()
    if git('rev-parse', 'HEAD') != pin:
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
exclude(panel, 'src-tauri/src/crash/mod.rs', 'mod upload;', 'spawn(uploader)', 'upload_pending_once')
exclude(panel, 'src-tauri/src/clipboard.rs', '/api/telemetry/', 'send_health_event')
exclude(panel, 'src-tauri/src/update.rs', 'check_for_updates_on_startup(app_clone)')
exclude(panel, 'src/renderer/components/SidebarMenu.vue', 'panelTelemetry', 'startAutoReport', 'useFeedbackReplies', 'devActivity.start()')
exclude(panel, 'src/renderer/toolbar/ToolbarApp.vue', 'assets.alkaidlab.com', 'fetch_remote_bytes', 'fetch_speech_phrases')
for file in ('src-tauri/src/controllermeta.rs', 'src-tauri/src/github_download.rs'):
    exclude(panel, file, 'ghproxy.com', 'ghfast.top', 'ghapi.hackhub.cn')
exclude(panel, 'src/renderer/home/index.vue', 'api.star-history.com', 'checkLatestVersion()')
exclude(ui, 'src/vue/MHomeDash.vue', '<MStarPrompt')
exclude(ui, 'src/vue/MErrorHost.vue', '@click="openForm"', '@click="openStopForm"', '<MDialog v-model="formOpen"')
exclude(ui, 'src/vue/MGuideChannel.vue', "value: 'prerelease'", '<MGuideUpdate ')
exclude(panel, 'src/renderer/components/SidebarMenu.vue', '<MFeedbackButton', '<MAnnouncement', '<DevReportHost')
exclude(panel, 'src/renderer/components/ControlPanelPage.vue', '<MSourceList', 'betaChannel')
exclude(host, 'src_assets/common/assets/web/composables/useVersion.js', 'AlkaidLab/foundation-sunshine')
exclude(ui, 'src/vue/MTrayRow.vue', 'data-id="sponsor"')
exclude(ui, 'src/vue/MCredits.vue', 'texts.creditsSponsors')
exclude(panel, 'src-tauri/src/tray/menu.rs', 'sponsor_submenu')
exclude(host, 'src_assets/common/assets/web/components/common/HelpPromos.vue', '<SponsorSheet')
exclude(host, 'src_assets/common/assets/web/components/layout/ShellUtils.vue', '<MSponsorButton')
exclude(host, 'src/confighttp/routes.cpp', 'ai::http::register_routes(')
exclude(host, 'src/nvhttp.cpp', 'ai_api::completions')
exclude(panel, 'src-tauri/src/main.rs', 'commands::ai_api_proxy', 'commands::capture_screenshot')
exclude(panel, 'src-tauri/src/app.rs', 'text_context::start(')
exclude(panel, 'src/renderer/components/SidebarMenu.vue', 'AI_ASSISTANT', '<AiAssistant')
exclude(panel, 'src/renderer/toolbar/ToolbarApp.vue', 'callVisionLLM', 'capture_screenshot', 'tryVisionSpeech')
exclude(panel, 'src/renderer/components/m3e/PanelOptions.vue', 't.petTool.vision', 'startObserving')
exclude(ui, 'src/vue/MAbout.vue', 'm-about__brandcard', 'brandCards')
print('Controles de privacidad verificados')
