# HTML 原生示例

[返回示例总目录](../../README.md) · [本章笔记与验收](../../../1-notes/01-web-fundamentals/1.1-html/README.md)

共 19 个零依赖原生 HTML 示例（共享 `./assets/semantics.css` 与 `./assets/forms-and-native.css`）。不自动提交数据，不需要账号；从仓库根目录启动 `python3 -m http.server 4173 --bind 127.0.0.1` 后按链接访问。媒体示例仅内置本地图片和提示音，视频由用户自行选择并在本机播放，不上传。

| 主题                                      | 示例                                                              | 笔记                                                                                                 |
| ----------------------------------------- | ----------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| 1.1.1.1.doctype-html                      | [运行示例](./1.1.1.1.doctype-html-demo.html)                      | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.1.1.doctype-html.md)                      |
| 1.1.1.2.header                            | [运行示例](./1.1.1.2.header-demo.html)                            | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.1.2.header.md)                            |
| 1.1.1.3.h1                                | [运行示例](./1.1.1.3.h1-demo.html)                                | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.1.3.h1.md)                                |
| 1.1.1.4.ul                                | [运行示例](./1.1.1.4.ul-demo.html)                                | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.1.4.ul.md)                                |
| 1.1.1.5.a-href                            | [运行示例](./1.1.1.5.a-href-demo.html)                            | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.1.5.a-href.md)                            |
| 1.1.1.6.img                               | [运行示例](./1.1.1.6.img-demo.html)                               | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.1.6.img.md)                               |
| 1.1.1.7.table                             | [运行示例](./1.1.1.7.table-demo.html)                             | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.1.7.table.md)                             |
| 1.1.1.8.meta                              | [运行示例](./1.1.1.8.meta-demo.html)                              | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.1.8.meta.md)                              |
| 1.1.2.1.form                              | [运行示例](./1.1.2.1.form-demo.html)                              | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.2.1.form.md)                              |
| 1.1.2.2.textarea                          | [运行示例](./1.1.2.2.textarea-demo.html)                          | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.2.2.textarea.md)                          |
| 1.1.2.3.required                          | [运行示例](./1.1.2.3.required-demo.html)                          | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.2.3.required.md)                          |
| 1.1.2.4.application-x-www-form-urlencoded | [运行示例](./1.1.2.4.application-x-www-form-urlencoded-demo.html) | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.2.4.application-x-www-form-urlencoded.md) |
| 1.1.2.5.item-1-1-2-5                      | [运行示例](./1.1.2.5.item-1-1-2-5-demo.html)                      | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.2.5.item-1-1-2-5.md)                      |
| 1.1.3.1.canvas                            | [运行示例](./1.1.3.1.canvas-demo.html)                            | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.3.1.canvas.md)                            |
| 1.1.3.2.svg                               | [运行示例](./1.1.3.2.svg-demo.html)                               | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.3.2.svg.md)                               |
| 1.1.3.3.template                          | [运行示例](./1.1.3.3.template-demo.html)                          | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.3.3.template.md)                          |
| 1.1.3.4.details                           | [运行示例](./1.1.3.4.details-demo.html)                           | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.3.4.details.md)                           |
| 1.1.3.5.data                              | [运行示例](./1.1.3.5.data-demo.html)                              | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.3.5.data.md)                              |
| 1.1.3.6.seo                               | [运行示例](./1.1.3.6.seo-demo.html)                               | [配套笔记](../../../1-notes/01-web-fundamentals/1.1-html/1.1.3.6.seo.md)                               |

表单提交页只在当前页面观察 FormData/编码，不调用真实业务服务。SEO 页供观察结构和元数据，不保证搜索排名。测试范围见[本轮验证记录](../../../../docs/verification-2026-11-24.md)。
