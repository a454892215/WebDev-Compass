# 1.1 HTML

[返回阶段 1](../README.md) · [知识地图](../../../../knowledge-map/01-foundation-stages-0-2.md)

本章从原生 HTML 文档出发，建立面向移动开发者的 Web 语义、表单协议与浏览器内置交互心智模型。共 19 个知识点，每篇配一个零依赖的离线可运行示例和带故障代码的独立练习。

## 前置、目标与推荐顺序

- **前置要求**：熟悉阶段 0 的文件系统、URL/HTTP 基础与浏览器 DevTools，无需任何前端框架经验。
- **核心目标**：能用正确的原生标签组织页面与表单，能解释客户端提交协议与约束边界，并能区分“HTML 结构语义”与“CSS 呈现/JS 行为”。
- **推荐节奏**：
  1. 先连续学完 **1.1.1 文档与语义** 和 **1.1.2.1–1.1.2.4 表单基础**（纯 HTML 结构与协议）。
  2. 涉及脚本交互的 **1.1.2.5（自定义校验）** 与 **1.1.3.1–1.1.3.5（Canvas、SVG 动态更新、Web Components、原生 dialog 脚本、dataset）**，初次阅读先理解标签职责并操作示例即可，待学完 1.3 JavaScript 的 DOM、事件与类后再回读并独立实现脚本部分。
- **推荐运行方式**：在仓库根目录运行 `python3 -m http.server 4173 --bind 127.0.0.1`，通过 `http://127.0.0.1:4173/learning/2-examples/01-web-fundamentals/1.1-html/` 访问示例，便于观察相对路径与资源加载。

## 知识点索引

| 知识点 | 正文 | 示例 | 练习 |
| --- | --- | --- | --- |
| 1.1.1.1 `<!DOCTYPE html>`、`<html>`、`<head>`、`<body>` 文档结构 | [笔记](./1.1.1.1.doctype-html.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.1.1.doctype-html-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.1.1.doctype-html.md) |
| 1.1.1.2 语义化标签：`<header>`、`<nav>`、`<main>`、`<section>`、`<article>`、`<aside>`、`<footer>` | [笔记](./1.1.1.2.header.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.1.2.header-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.1.2.header.md) |
| 1.1.1.3 标题与文本：`<h1>`–`<h6>`、`<p>`、`<span>`、`<strong>`、`<em>`、`<br>`、`<hr>` | [笔记](./1.1.1.3.h1.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.1.3.h1-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.1.3.h1.md) |
| 1.1.1.4 列表：`<ul>`、`<ol>`、`<li>`、`<dl>`、`<dt>`、`<dd>` | [笔记](./1.1.1.4.ul.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.1.4.ul-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.1.4.ul.md) |
| 1.1.1.5 链接与导航：`<a href>`、锚点、相对路径与绝对路径 | [笔记](./1.1.1.5.a-href.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.1.5.a-href-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.1.5.a-href.md) |
| 1.1.1.6 图片与媒体：`<img>`、`<picture>`、`<video>`、`<audio>`、`<source>`、`<figure>`、`<figcaption>` | [笔记](./1.1.1.6.img.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.1.6.img-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.1.6.img.md) |
| 1.1.1.7 表格：`<table>`、`<thead>`、`<tbody>`、`<tr>`、`<th>`、`<td>`、`<caption>` | [笔记](./1.1.1.7.table.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.1.7.table-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.1.7.table.md) |
| 1.1.1.8 元信息：`<meta>`（charset、viewport、description、OG 标签）、`<title>`、`<link>`、`<script>` | [笔记](./1.1.1.8.meta.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.1.8.meta-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.1.8.meta.md) |
| 1.1.2.1 表单：`<form>`、`<input>` 各类型（text、password、email、number、checkbox、radio、file、hidden 等） | [笔记](./1.1.2.1.form.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.2.1.form-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.2.1.form.md) |
| 1.1.2.2 `<textarea>`、`<select>`、`<option>`、`<optgroup>`、`<button>`、`<label>`、`<fieldset>`、`<legend>` | [笔记](./1.1.2.2.textarea.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.2.2.textarea-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.2.2.textarea.md) |
| 1.1.2.3 表单属性：`required`、`disabled`、`readonly`、`placeholder`、`pattern`、`min`/`max`、`autocomplete` | [笔记](./1.1.2.3.required.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.2.3.required-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.2.3.required.md) |
| 1.1.2.4 表单提交：method、action、enctype（`application/x-www-form-urlencoded`、`multipart/form-data`） | [笔记](./1.1.2.4.application-x-www-form-urlencoded.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.2.4.application-x-www-form-urlencoded-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.2.4.application-x-www-form-urlencoded.md) |
| 1.1.2.5 原生表单验证与自定义验证提示 *(JS 回读)* | [笔记](./1.1.2.5.item-1-1-2-5.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.2.5.item-1-1-2-5-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.2.5.item-1-1-2-5.md) |
| 1.1.3.1 `<canvas>` 2D 绘图基础 *(JS 回读)* | [笔记](./1.1.3.1.canvas.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.3.1.canvas-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.3.1.canvas.md) |
| 1.1.3.2 `<svg>` 矢量图形基础 *(动态部分 JS 回读)* | [笔记](./1.1.3.2.svg.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.3.2.svg-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.3.2.svg.md) |
| 1.1.3.3 `<template>`、`<slot>`（Web Components 基础） *(JS 回读)* | [笔记](./1.1.3.3.template.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.3.3.template-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.3.3.template.md) |
| 1.1.3.4 `<details>` / `<summary>`、`<dialog>`、`<progress>`、`<meter>` *(dialog 脚本 JS 回读)* | [笔记](./1.1.3.4.details.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.3.4.details-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.3.4.details.md) |
| 1.1.3.5 `data-*` 自定义属性 *(JS 回读)* | [笔记](./1.1.3.5.data.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.3.5.data-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.3.5.data.md) |
| 1.1.3.6 SEO 基础：语义化、标题层级、meta description、结构化数据（JSON-LD） | [笔记](./1.1.3.6.seo.md) | [示例](../../../2-examples/01-web-fundamentals/1.1-html/1.1.3.6.seo-demo.html) | [练习](../../../3-exercises/01-web-fundamentals/1.1-html/1.1.3.6.seo.md) |

## 本章产出与自检标准

- 能用语义标签、连续标题层级和合适列表组织文档，严格区分导航链接 `<a>` 与动作按钮 `<button>`。
- 能编写带显式 `<label>`、可键盘操作的表单，讲清 `disabled` / `readonly` / `name` 对提交的影响，并区分 URL 编码、`multipart/form-data` 与 Fetch JSON。
- 能为图片、音频、Canvas 和 SVG 提供等价文字说明，正确使用原生 `<details>`、`<dialog>`、`<progress>` 与 `<meter>`。
- 能在桌面与 390px 窄视口下检查溢出、焦点、资源加载和控制台错误。
