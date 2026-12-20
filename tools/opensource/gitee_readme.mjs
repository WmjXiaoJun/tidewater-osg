// Convert the READMEs for the gitee `tidewater` branch: image/video links under docs/
// become absolute gitee raw URLs (so they render on Gitee regardless of relative-path handling),
// and a short gitee note is prepended. Run inside a checkout of the branch you are about to push.
//   node tools/opensource/gitee_readme.mjs
import fs from 'node:fs';
const base = 'https://gitee.com/XiaoXiaowj/osgverse/raw/tidewater/';
const files = ['README.md', 'README.en.md'];
const noteZh = "> **Gitee 镜像说明**：`tidewater` 是唯一维护分支（默认）——完整工作树（osgVerse 引擎快照 = 上游 `xarray/osgverse` master `f524d9a0` + 复刻 + 工具/文档/参考静帧）+ 中文 README 与效果图；图片/视频使用 Gitee raw 绝对地址。上游 PR #36 已合并进 `xarray/osgverse`（演示位于 `applications/game_tidewater/`）；Wave 15/16 的改动直接维护在本分支，不再另建分支。GitHub 仅复刻部分：<https://github.com/WmjXiaoJun/tidewater-osg>。";
const noteEn = "> **Gitee mirror note**: `tidewater` is the single maintained branch (default) — the full worktree (osgVerse engine snapshot = upstream `xarray/osgverse` master `f524d9a0` + port + tools/docs/reference stills) with the Chinese README and gallery; images/videos use absolute Gitee raw URLs. Upstream PR #36 merged into `xarray/osgverse` (demo at `applications/game_tidewater/`); Wave 15/16 changes are maintained directly on this branch, no more long-lived branches. GitHub port-only repo: <https://github.com/WmjXiaoJun/tidewater-osg>.";
for (const f of files) {
  if (!fs.existsSync(f)) continue;
  let s = fs.readFileSync(f, 'utf8');
  s = s.replace(/\]\((docs\/[^)\s]+?\.(?:jpg|jpeg|png|mp4|gif))\)/gi, (m, p) => '](' + base + p + ')');
  if (f === 'README.md' && !s.includes('Gitee 镜像说明')) {
    s = s.replace(/^(# [^\n]+\n)/m, (m) => m + '\n' + noteZh + '\n');
  }
  if (f === 'README.en.md' && !s.includes('Gitee mirror note')) {
    s = s.replace(/^(# [^\n]+\n)/m, (m) => m + '\n' + noteEn + '\n');
  }
  fs.writeFileSync(f, s);
  console.log('gitee-readme: updated ' + f);
}
