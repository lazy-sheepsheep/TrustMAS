# TrustMAS 2027 Workshop 网站

英文静态网站，以本目录的 `Workshop Proposal - TrustMAS(1).pdf` 为内容依据。提案不等于获批公告，公开前请由组委会核准。页面使用 HTML5、独立 CSS 和原生 JavaScript；Bootstrap 5.3.3 样式及 MIT 许可证随站分发，无 CDN、数据库、后端或线上构建依赖。

## 本地预览

用 VS Code 打开本目录，直接在浏览器打开 `index.html` 即可。也可以使用 Python 3 在 VS Code 终端运行 `python -m http.server 8000 --bind 127.0.0.1`，访问 `http://127.0.0.1:8000/`，按 Ctrl+C 停止。Windows 可将 `python` 换为 `py -3`。无需安装 Live Server。

## 文件与更新

- 根目录 10 个 `.html` 是完整可部署页面；关闭 JavaScript 后仍可阅读、展开分组菜单和导航。
- `tools/build.py` 是维护源（仅 Python 标准库）。`DATES` 管理首页与日期页，`CHAIRS` 管理委员会和讲者单位，`AGENDA` 管理日程，`TOPICS` 管理征稿方向。`contents()` 维护各页说明，`build()` 和 `navigation()` 维护公共页头、导航和页脚。
- 修改后运行 `python tools/build.py`，将生成的 HTML 一同更新。不要仅修改生成页，下次生成会覆盖。
- `assets/css/site.css`、`assets/js/site.js` 分别控制视觉和菜单增强；`assets/vendor/bootstrap/` 保存第三方资源。站内路径均相对于同层页面。
- `assets/images/mark.svg` 是非官方临时标志；`network.svg` 是装饰示意图；`portrait.svg` 是讲者照片占位。收到获准使用的照片后，为每位讲者设置独立图片路径和对应替代文本。
- TPC、投稿地址、报名、邮箱、报告标题待确认。未确认前不要加入空链接或借用主会议的投稿链接。替换占位时同时核实首页的提案状态、日期和页脚。议程末段时长在 PDF 表格与正文中不同，当前按表格展示并显式提示。

## GitHub Pages

1. 建立用于发布的 GitHub 仓库。将根目录所有 `.html` 和完整 `assets/` 复制到发布分支根目录，保持大小写和层级；无需上传内部 proposal PDF 或维护脚本。
2. 在仓库 Settings → Pages 中选择 Deploy from a branch，指定该分支与 `/(root)` 并保存。
3. 发布完成后，从 Pages 提供的地址进入，逐页检查导航、图片和样式。项目路径如 `/TrustMAS/` 不需要修改资源地址。更新时重新复制生成页及有变动的资源。

## Nginx

将全部 HTML 和 `assets/` 上传至 `/var/www/workshops/trustmas/`。把下面的 location 加入对应域名现有的 `server` 块（使用标准的 `mime.types` 配置）：

```nginx
location = /trustmas { return 301 /trustmas/; }
location /trustmas/ {
    root /var/www/workshops;
    index index.html;
    try_files $uri $uri/ =404;
}
```

运行 `sudo nginx -t`，通过后执行 `sudo systemctl reload nginx`。打开该域名的 `/trustmas/` 验证。若部署到域名根目录，改为 `location /` 并将 `root` 指向实际包含 `index.html` 的目录。

## 发布前核对

在手机、平板和桌面尺寸打开全部页面；用 Tab 和 Enter 展开菜单并访问子页，用 Escape 关闭菜单，检查跳过导航链接、表格标题、照片替代文本和浏览器网络面板。请勿将 PDF 内部的投稿量与录用率预测作为正式承诺。
