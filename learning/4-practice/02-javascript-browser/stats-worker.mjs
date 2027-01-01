// Worker 线程无法访问 document/DOM；消息经结构化克隆传递，原样带回 revision 供主线程过滤过期结果。
self.addEventListener('message', ({ data }) => {
  if (
    !data ||
    !Number.isInteger(data.revision) ||
    !Array.isArray(data.titles) ||
    !data.titles.every(x => typeof x === 'string')
  ) {
    return
  }

  // 使用 [...title].length 按 Unicode 码点统计（避免把代理对拆成 2 个 UTF-16 码元）。
  const characters = data.titles.reduce((n, title) => n + [...title].length, 0)

  self.postMessage({
    revision: data.revision,
    count: data.titles.length,
    characters,
  })
})
