# 阶段 0 四部分逐点质量审查

日期：2026-11-24；执行起点 14:53:59 UTC。按 [AUTHORING 总则](../AUTHORING.md) R01–R09 审查全部 19 点的理论、示例、练习和综合任务。首次审查**不达标**，因为 SOP/CSRF、SPA/SSR、URL 注入和演示真实性等阻断性问题；本轮修正后按声明的教学范围判为**资料质量达标**。学习者掌握、生产安全能力和未执行外网/编辑器UI任务不在通过声明内。全仓 R09 状态联动由主代理最终核验。

## 发现与修正闭环

| 问题 | 修正与复验 |
| --- | --- |
| 把SOP当成完整CSRF防护；跨源请求一律已发出 | 改正读取/写入区别、简单请求/预检、SameSite/Origin/Token及WebView桥边界；本地三分支CORS浏览器验证 |
| 把SPA绑定空壳、完整JS包、SSR等；日志伪装API请求 | 独立导航与渲染维度，模拟日志显式标注；补初始深链接、返回初始条目恢复并实测 |
| HTML理论链接迁移错误，Markdown检查未覆盖 | 修正阶段0内部href并通过真实HTTP逐条读取对应md验证 |
| URL查询参数直插innerHTML，DevTools返回数据拼HTML | 使用textContent/DOM节点；构造含img/onerror的参数实测无注入节点 |
| 公网API与站点CORS行为不确定 | 新增双端口loopback fixture，GET/POST/HTTP404/CORS均本地可复现 |
| 工具链、Git、Cookie、TLS、WS的绝对或过时表述 | 逐篇修正，补官方来源与日期；运行CLI、临时Git、CRUD、WS专项 |
| 索引仍暗示阶段0未复审或练习自动代表掌握 | 本范围更新前置、顺序、来源与状态边界，保留公网与生产未验证范围 |

## R01–R09

| 规则 | 本范围结论与依据 |
| --- | --- |
| R01 | 19编号四部分审读，结构脚本19/19；未添加新知识点或改变学习勾选 |
| R02 | 阶段入口补前置/目标/产出/顺序；0阶段先观察片段，阶段1–2才要求从零实现，Vite/Nuxt不作为先修 |
| R03 | 19篇核心机制复审并补来源/日期；纠正网络安全和移动端类比 |
| R04 | 本地GET/POST/CORS、HTTP状态、URL、Storage、REST、WS与Node CLI实际验证；网络清单与配置样本明确类型 |
| R05 | 19份练习含实际动作、至少两标准、排错与参考；任务难度对应观察和已有编程经验 |
| R06 | 19项综合观察按编号关联；共享阶段1项目为观察对象，未硬塞生产能力 |
| R07 | 同源/同站/认证、渲染/导航、模拟/实测术语一致；页面语义、label、文本插入、窄屏与失败反馈复验 |
| R08 | 已发现阻断性问题修正；本轮运行证据与限制如下。无遗留必达缺陷 |
| R09 | 本范围索引、来源与交接已更新；全仓进度和最终阶段记录由主代理集成，学习者勾选保留 |

## 实际验证记录

- 浏览器 Chrome 158.0.8127.37 后台运行，7页 × 390/1440 CSS像素视口 = **14通过**；报告见 [JSON](./stage-0-browser.json)。包含同源/允许CORS/拒绝CORS、真实POST回显、HTTP201/404、SPA深链接与后退、URL恶意参数文本化、坏URL错误、Storage刷新及独立标签。
- REST服务自选4184：列表200、创建201、PATCH200、删除204且正文空、删除后404、坏JSON400。WS4183：两个标签连接后广播可见。使用原零依赖服务，未声称完整RFC/认证/心跳/生产安全通过。
- package-demo：本轮执行 `npm run info` 与 `npm start` 均退出0，Node v26.0.0；依赖已存在，未执行干净安装、未据本机版本规定团队版本。
- 临时Git仓库执行分支/提交/快进/取消暂存，快进后提交计数仍为2，取消暂存保留文件；未推送、未改真实仓库历史。
- 阶段0范围 Node/内联脚本语法14项通过，JSON配置可解析。
- `python3 scripts/check_knowledge.py --report` 阶段0内容完成时零错误（其他并行文档的临时未落地入口由主代理收尾），`python3 scripts/check_learning_delivery.py --stage 0` 19/19。总仓数量由主代理最终复跑。

复跑浏览器：先启动 `node learning/2-examples/00-environment/server.mjs`（4180/4181），另以 `PORT=4184` 启REST、`PORT=4183` 启WS，然后：

```bash
PLAYWRIGHT_MODULE=/absolute/path/to/playwright-core/index.mjs node learning/2-examples/00-environment/verify.mjs
```

未执行：真实移动设备、完整编辑器UI/扩展安装、屏幕阅读器、完整多浏览器、公网DNS/CDN/TLS与h2/h3性能比较、移动端框架运行、真实认证/部署。对应清单保留可执行步骤和“未验证”说明；这些外部观察不伪装为本地服务验证，也不阻断本阶段基础教材交付。

## 查阅依据

先检索 `cors cookies security` 并阅读 [Modern Web Guidance Security](https://developer.chrome.com/docs/modern-web-guidance/guides/security/security) 与 [HTML](https://developer.chrome.com/docs/modern-web-guidance/guides/html/html)。Node、Git、通用DNS/TLS没有在MWG中找到可覆盖全部细节的专门指南，继续阅读MDN、Node/Corepack、npm、Git、VS Code与Vite官方正文；具体链接已写入每篇“核对来源（2026-11-24）”。核心采用决策：CORS授权读取不代替认证/CSRF；原生语义、明确标签、避免不可信HTML拼接；平台差异必须说明。

## 逐点四部分审查

### 0.1.1：通过

- 理论：区分本地/远端服务器、HTTP交互与纯本地交互，静态资源并非永不变化。
- 示例：本地GET数组与POST201回显运行，标明不持久化。
- 独立练习：读取/创建/停服分类具体。
- 综合任务：对应请求流向与客户端/服务器职责。

### 0.1.2：通过

- 理论：修正JS逐行编译、GPU简化和固定RN Bridge类比，原生与WebView分开。
- 示例：DevTools页面DOM/网络/Storage运行，面板手动操作作为学习步骤。
- 独立练习：DOM/CSS/断点和刷新恢复有明确产出。
- 综合任务：运行期与源文件差异观察对应目标。

### 0.1.3：通过

- 理论：明确导航组织和SSR/SSG渲染时机是不同维度；RN仅类比，框架主线改Vue/Nuxt。
- 示例：真实文档导航/客户端切换区分，假fetch标为模拟；深链接与回到初始历史条目已复验。
- 独立练习：要求区分真实导航、History和模拟日志。
- 综合任务：项目锚点不冒充SPA路由。

### 0.1.4：通过

- 理论：修正SOP/CSRF、预检阻断、Cookie非端口隔离、模块/font CORS和原生桥边界。
- 示例：替换外网误标同源演示，双端口同源/允许CORS/拒绝CORS三分支实测。
- 独立练习：origin逐项比较及错误分类具体。
- 综合任务：跨源成功不等于同源，有对应证据任务。

### 0.1.5：通过

- 理论：删除RN就是SPA与架构完全相同等绝对类比，修正Vue/Nuxt主线。
- 示例：复用本地REST实测，类比无需新造工程。
- 独立练习：三项可迁移/三项差异可验收。
- 综合任务：平台边界与桌面手机业务/UI取舍对照。

### 0.2.1：通过

- 理论：补Node支持周期、Corepack不随25+分发、pnpm布局非安全边界及版本示意说明。
- 示例：npm info/start运行成功；复用既有依赖，未执行全新安装。
- 独立练习：版本记录、目录与scripts排错明确。
- 综合任务：manifest/lock/运行工具职责任务可做。

### 0.2.2：通过

- 理论：扩展兼容性有条件，明确ESLint依赖与规则不由扩展自动提供。
- 示例：配置JSON审读与样本静态页面；完整编辑器UI/扩展安装未执行且不声称通过。
- 独立练习：格式化/CLI/个人配置分界清楚。
- 综合任务：编辑器与命令检查分别记录。

### 0.2.3：通过

- 理论：删除无依据80%数字，修正Disable cache作用与性能阶段索引。
- 示例：远端Fetch改本地、返回值textContent构建；网络与Storage行为实测。
- 独立练习：断点/布局复现报告有预期和实际。
- 综合任务：面板证据不把清空Console当修复。

### 0.2.4：通过

- 理论：修正fast-forward不造merge commit；中文提交与选择暂存，远程操作需授权。
- 示例：临时仓库实测快进提交数不增加、取消暂存保留文件；未推送。
- 独立练习：工作区/暂存/提交分清，操作限临时仓库。
- 综合任务：提交范围与凭据检查对应目标。

### 0.2.5：通过

- 理论：修正构建时/运行时与HMR回退边界，避免宣称完全等价。
- 示例：package-demo info/start运行；Vite HMR本章为机制对照，后续阶段3实作。
- 独立练习：依赖层级、锁文件、版本复现具体。
- 综合任务：项目环境观察无需此时先会Vite。

### 0.3.1：通过

- 理论：URLSearchParams空格+与路径%20分开；fragment不传服务端。
- 示例：修复查询值innerHTML注入，攻击样本文本化/无img节点、坏URL反馈实测。
- 独立练习：重复参数、编码、默认端口可观察。
- 综合任务：URL解析与HTTP地址证据对应。

### 0.3.2：通过

- 理论：明确HTTP1文本示意、2xx不等于业务成功、204空响应与混合内容所属上下文。
- 示例：本地201/404页面与REST状态/响应头实际运行。
- 独立练习：区分HTTP错误与传输异常。
- 综合任务：方法状态头部正文记录对应。

### 0.3.3：通过

- 理论：补现代浏览器Server Push收缩、QUIC TLS1.3和共享拥塞影响。
- 示例：Protocol清单明确未执行公网h2/h3对照；本地HTTP1服务可观察，不伪造协议。
- 独立练习：本地与外网分开、无法观测可记未验证。
- 综合任务：传输机制分析可在本阶段完成。

### 0.3.4：通过

- 理论：修正持久性绝对说法，补same-site/origin、HttpOnly和credentials限制。
- 示例：标签页独立/刷新/localStorage实测，补可见label；HttpOnly未假称JS验证。
- 独立练习：仅测试键且涵盖副本/共享误判。
- 综合任务：Session/Storage职责和凭据边界对应。

### 0.3.5：通过

- 理论：修正固定示例IP、DNS备案混淆及TTL简化说明。
- 示例：DNS/CDN为观察清单，公网查询和命中未实测；明确缓存线索非单头定论。
- 独立练习：可选外网观察有未验证出口。
- 综合任务：IP直连没有DNS耗时可解释。

### 0.3.6：通过

- 理论：TLS1.3证书签名和临时密钥协商分开；混合内容升级/阻止有边界。
- 示例：证书/TLS为观察清单；本轮未外网TLS测试，不绕过证书警告。
- 独立练习：证书/传输/授权三层区别可验收。
- 综合任务：本地HTTP不能代替公网TLS结论。

### 0.3.7：通过

- 理论：明确严格REST无状态与工程Cookie Session折中，修正伪JSON示例。
- 示例：本地CRUD、204空体、404、坏JSON400实测；教学内存边界明确。
- 独立练习：处理空响应且记录重启丢失。
- 综合任务：资源/方法语义与持久化边界对应。

### 0.3.8：通过

- 理论：补HTTP1升级示意范围、浏览器不暴露协议ping、不能任意Authorization、Origin非认证。
- 示例：两个页面实际open/message广播通过；极简帧实现无完整ping/分片/鉴权，禁止生产复用。
- 独立练习：服务关闭/手动重连步骤具体，不能宣称自动重连。
- 综合任务：握手帧与HTTP请求区分明确。

### 0.3.9：通过

- 理论：修正Retrofit baseUrl、CancelToken弃用、TS不做运行期验证，移除绕过Pinning建议。
- 示例：复用已运行本地REST，平台伪代码对照不称真机或完整移动工程。
- 独立练习：传输/HTTP/JSON/业务分类具体。
- 综合任务：不新增axios依赖，契约复用与平台差异对应。

## 2026-11-26：0.1.4 CORS 配置方向专项复核

本次仅修订 0.1.4 理论文案，未改示例 HTML、服务、练习或综合任务。按 R01–R09 复核受影响的四部分衔接：

- R02/R03：沿用“api 网页 → app 资源”的明确角色图，加入双向响应头对照表；说明响应头由目标服务器返回、值为请求网页的源，双向授权独立。先说明普通无跨源凭据 GET，再说明反方向预检和 Cookie 条件。
- R03/R07：纠正 CORS 拒绝发生在 fetch 而非 res.json 的标注；用隐私响应读取说明 SOP，再单独说明 CSRF 写入风险；收紧原生网络请求的绝对类比。修正 Vite 无路径重写时的实际目标路径。
- R04/R07：对照现有 HTML 的三个实际按钮与请求 URL，修正笔记操作步骤；本地示例、独立练习和综合任务仍对应同源判断、CORS 许可及错误分类。示意域名不作为在线可运行服务。
- R01/R05/R06/R09：知识点编号与四部分契约保持，练习和综合任务已有来源比较、跨源成功仍跨源及错误分类验收，不增加重复任务；移除阶段 5 链接过时的“待补充”。
- R08：本轮进行文案技术复核、全库正文与四部分结构检查及阶段 0 验收记录检查。HTML 和运行逻辑未变，复用 2026-11-24 的 `stage-0-browser.json` 中本地同源/允许 CORS/拒绝 CORS 证据；没有本轮浏览器重跑或真实学习者试学。其余 18 点沿用原审查，本次不声称重新完整实测阶段 0。

核对来源：[Modern Web Guidance Security / CORS](https://developer.chrome.com/docs/modern-web-guidance/guides/security/security#cross-origin-resource-sharing-cors)、[MDN Access-Control-Allow-Origin](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Access-Control-Allow-Origin)。

## 2026-11-26：0.1.4 Cookie 读取、发送与响应读取专项复核

本次按 R01–R09 对 0.1.4 的补充文案及四部分衔接做增量审查，其余 18 点沿用原审查，不称本轮全阶段重新实测。

- R02/R03/R07：新增三种行为对照与银行页面已关闭的五步过程，明确恶意网页可以尝试发起请求，Cookie 由浏览器按目标匹配并发给银行，不需要网页 JS 先取得其值。区分 HttpOnly 的脚本读取限制与网络发送，以及 DOM/内存/存储访问和服务器接口请求。
- R03：复核 fetch 默认 same-origin、include/omit、Cookie 有效期与作用域、Secure、跨站 fetch 下的 SameSite、第三方屏蔽与分区限制；说明普通 GET 不因 include 自动触发预检，预检许可与实际响应读取分开。CORS 响应头不意味着服务器返回后才允许发送 Cookie。
- R01/R04/R05/R06：编号和四部分契约未变；已阅读现有示例实际 fetch 与按钮逻辑、独立练习和综合观察任务。既有本地双端口实验仅对应源判断与 CORS 读取，没有登录 Cookie 或跨站 Cookie fixture，正文新增明确边界，未将新银行示意冒充已有实验。
- R08/R09：本轮仅改 Markdown 与审查记录，执行正文链接、四部分结构、阶段 0 验收记录及差异检查。未更改 HTML/服务或运行逻辑；2026-11-24 stage-0-browser.json 仅复用于原有本地 CORS 读取行为，不作为新 Cookie 场景的实测证据。本轮没有浏览器重跑、真实银行请求或真实学习者试学。

来源：Modern Web Guidance Security 的 CORS 正文、MDN Using Fetch 的 Including credentials 与 Making cross-origin requests、MDN Set-Cookie 的 Domain/HttpOnly/SameSite 等属性（正文已列出链接）。

## 2026-11-26：0.3.4 Cookie、Session 与 Token 职责专项复核

按 R01–R09 增量复核 0.3.4，0.1.4 增加指向概念正文的链接；其余内容沿用原审查，不表示本轮重新实测全阶段。

- R02/R03：用“客户端会话 ID → 服务端 Redis/数据库记录”解释传统服务端 Session；对照 Android/Flutter 的保存 Token、拦截器携带凭据、服务器验证、退出流程。区分整个 Session 机制、Session 记录、Session ID/Token 和 Cookie，未声称客户端不存在广义会话概念。
- R03/R07：明确 Set-Cookie 响应头与 Cookie 请求头，sid 是应用名称；修正 Session 作用范围“随 Cookie 策略”及“JWT 必然无服务端状态”的简化表述。随机 Token 也可对应服务端会话，JWT 与 Cookie/Bearer 的组合互不排斥；具体服务端验证不由客户端携带方式决定。
- R01/R04/R05/R06：编号及四部分映射不变。已对照 0.3.4 的存储示例代码、独立练习和综合任务，仍对应 Cookie/Storage 与服务端 Session 的边界。正文标明现有 HTML 没有实现登录或 Redis/Session；新增结构和移动端流程为机制示意，不声称新增可运行认证系统。0.1.4 仅补导航，不改变原请求演示。
- R08/R09：本轮进行文案复核、链接、四部分结构、阶段 0 验收记录和差异检查；HTML、服务及运行代码未改，既有存储/CORS 的 2026-11-24 浏览器证据仅按原范围复用。没有本轮浏览器、移动端真机或真实登录测试，未把原理示意记为实测。

来源：Modern Web Guidance Security / Secure Cookies、MDN HTTP Cookies、OWASP Session Management（正文已列链接）。阶段 5 的 5.2.1/5.2.3 既有会话轮换、撤销和登录恢复说明已对照阅读，本次不重复扩写。
