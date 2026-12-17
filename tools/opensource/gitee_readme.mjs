// Convert the READMEs for the gitee `tidewater` showcase branch: image/video links under docs/
// become absolute gitee raw URLs (so they render on Gitee regardless of relative-path handling),
// and a short gitee note is prepended. Run inside a checkout of the branch you are about to push.
//   node tools/opensource/gitee_readme.mjs
import fs from 'node:fs';
const base = 'https://gitee.com/XiaoXiaowj/osgverse/raw/tidewater/';
const files = ['README.md', 'README.en.md'];
for (const f of files) {
  if (!fs.existsSync(f)) continue;
  let s = fs.readFileSync(f, 'utf8');
  s = s.replace(/\]\((docs\/[^)\s]+?\.(?:jpg|jpeg|png|mp4|gif))\)/gi, (m, p) => `](${base}${p})`);
  if (f === 'README.md' && !s.includes('Gitee 镜像说明')) {
    s = s.replace(/^(# [^\n]+\n)/m, `$1\n> **Gitee 镜像说明**：本页（\`tidewater\` 分支）是完整工作树（osgVerse 引擎快照 = 上游 f524d9a0 + 复刻 + 工具/文档/参考静帧）+ 中文 README 与效果图；图片/视频使用 Gitee raw 绝对地址。上游 PR：Wave 15 <https://gitee.com/xarray/osgverse/pulls/37>（PR #36 已合并并重排为 applications/game_tidewater）；GitHub 仅复刻部分：<https://github.com/WmjXiaoJun/tidewater-osg>。\n`);
  }
  if (f === 'README.en.md' && !s.includes('Gitee mirror note')) {
    s = s.replace(/^(# [^\n]+\n)/m, `$1\n> **Gitee mirror note**: this branch (\`tidewater\`) is the full worktree (osgVerse engine snapshot + port + tools/docs/reference stills) with the Chinese README and gallery; images/videos use absolute Gitee raw URLs. Upstream PRs: Wave 15 <https://gitee.com/xarray/osgverse/pulls/37> (PR #36 merged upstream into applications/game_tidewater); GitHub port-only repo: <https://github.com/WmjXiaoJun/tidewater-osg>.\n`);
  }
  fs.writeFileSync(f, s);
  console.log('gitee-readme: updated ' + f);
}
