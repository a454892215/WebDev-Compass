# 0.3.7 REST API 迷你示例

对应笔记：[0.3.7 RESTful API](../../../../1-notes/00-environment/0.3-network-basics/0.3.7.restful-api.md) · [阶段 0 示例入口](../../README.md)

零依赖 Node.js HTTP 服务，在**进程内存**中实现 `users` 资源的 CRUD 演示（服务仅监听本机 loopback `127.0.0.1`）。

> **教学边界说明**：
> - 所有数据仅保存在服务端内存中，**按 `Ctrl+C` 停止并重启 `server.js` 后会恢复为初始 2 条用户数据**（无数据库持久化）。
> - 本示例聚焦 `GET` / `POST` / `PATCH` / `DELETE` 四种常见方法，**有意省略 `PUT` 全量替换**，避免演示接口过于臃肿。

## 运行方式

```bash
cd learning/2-examples/00-environment/0.3-network-basics/0.3.7.rest-api-demo
node server.js
```

启动后在浏览器打开 `http://127.0.0.1:3787`，或另开终端用 `curl` 调试：

```bash
# 列表（200）
curl http://127.0.0.1:3787/api/users

# 详情（200）
curl http://127.0.0.1:3787/api/users/1

# 创建（201）
curl -X POST http://127.0.0.1:3787/api/users \
  -H 'Content-Type: application/json' \
  -d '{"name":"Grace","email":"grace@example.com"}'

# 缺字段校验失败（400）
curl -X POST http://127.0.0.1:3787/api/users \
  -H 'Content-Type: application/json' \
  -d '{"name":"OnlyName"}'

# 删除（204 No Content，空响应体）
curl -i -X DELETE http://127.0.0.1:3787/api/users/1
```

## 接口约定

| 方法 | 路径 | 预期状态码与说明 |
| --- | --- | --- |
| `GET` | `/api/users` | `200`：返回 `{ data, meta }` 列表 |
| `GET` | `/api/users/:id` | `200`：返回单条用户；不存在则返回 `404` 统一错误体 |
| `POST` | `/api/users` | `201`：创建成功；缺 `name`/`email` 或非法 JSON 返回 `400` |
| `PATCH` | `/api/users/:id` | `200`：部分更新字段；不存在返回 `404` |
| `DELETE` | `/api/users/:id` | `204`：删除成功且**响应体为空**；不存在返回 `404` |

## 观察要点

1. 打开 DevTools → **Network**，对照每次按钮点击的 Method、Status、Request Payload 与 JSON 响应结构。
2. 点击「DELETE」后，观察页面与 Network 中 `204 No Content` 的空响应体，理解为何不能直接 `res.json()`。
3. 尝试点击「POST 缺字段（400）」与「GET 不存在的 id（404）」，核对统一错误体 `{ error: { code, message, details } }`。
4. 在终端重启 `node server.js` 并刷新列表，验证内存存储与持久化数据库的生命周期区别。
