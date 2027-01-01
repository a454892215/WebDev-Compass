// 仅读写本教学案例专用的数据库与主题键；写入操作必须在事务 complete 后才算成功。
const DATABASE = 'webdev-stage2-reading-v1'
export const THEME_KEY = 'webdev-stage2-theme-v1'

function abortError() {
  return new DOMException('操作已取消', 'AbortError')
}

function openDatabase() {
  return new Promise((resolve, reject) => {
    if (!globalThis.indexedDB) {
      reject(new Error('此环境没有 IndexedDB'))
      return
    }

    let settled = false
    const request = indexedDB.open(DATABASE, 1)

    request.onupgradeneeded = () => {
      request.result.createObjectStore('drafts', { keyPath: 'id' })
    }

    request.onblocked = () => {
      settled = true
      reject(new Error('数据库升级被其他页面阻塞，请关闭本例旧页面再试'))
    }

    request.onerror = () => {
      settled = true
      reject(request.error || new Error('数据库打开失败'))
    }

    request.onsuccess = () => {
      const db = request.result
      // 响应其他标签页发起的版本升级请求，主动关闭旧连接以避免阻塞。
      db.onversionchange = () => db.close()
      if (settled) {
        db.close()
        return
      }
      settled = true
      resolve(db)
    }
  })
}

/**
 * 封装单次 IndexedDB 事务生命周期：
 * - 等 tx.oncomplete 再 resolve。此时事务已提交，但数据可能尚未写入物理磁盘。
 * - 监听外部 AbortSignal：未提交时尝试 tx.abort()，已提交则无法撤回；
 * - 无论成功或失败，finally 中都关闭数据库连接，避免长期占用连接阻塞升级。
 */
async function transaction(mode, action, signal) {
  if (signal?.aborted) throw abortError()

  const db = await openDatabase()
  if (signal?.aborted) {
    db.close()
    throw abortError()
  }

  try {
    return await new Promise((resolve, reject) => {
      const tx = db.transaction('drafts', mode)
      let result

      const abort = () => {
        try {
          tx.abort()
        } catch {
          // 事务已经提交或中止，取消无法回滚已提交的数据。
        }
      }

      const cleanup = () => signal?.removeEventListener('abort', abort)

      tx.oncomplete = () => {
        cleanup()
        resolve(result)
      }

      tx.onabort = () => {
        cleanup()
        reject(tx.error || abortError())
      }

      tx.onerror = () => {
        // 请求级错误默认会冒泡并中止整个事务，最终由 tx.onabort 统一 reject。
      }

      signal?.addEventListener('abort', abort, { once: true })

      try {
        const request = action(tx.objectStore('drafts'))
        request.onsuccess = () => {
          result = request.result
        }
      } catch (error) {
        cleanup()
        abort()
        reject(error)
      }
    })
  } finally {
    db.close()
  }
}

export function saveDraft(text, signal) {
  return transaction(
    'readwrite',
    store => store.put({ id: 'main', text, updatedAt: Date.now() }),
    signal,
  )
}

export async function readDraft(signal) {
  const value = await transaction('readonly', store => store.get('main'), signal)
  if (value !== undefined && (!value || typeof value.text !== 'string' || value.text.length > 2000)) {
    throw new Error('草稿结构不正确，请删除本例草稿后重试')
  }
  return value?.text ?? ''
}

export function removeDraft(signal) {
  return transaction('readwrite', store => store.delete('main'), signal)
}
