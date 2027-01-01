export const databaseName = 'webdev-stage2-storage-lab';

export function openDatabase() {
  return new Promise((resolve, reject) => {
    let rejected = false;
    const request = indexedDB.open(databaseName, 1);

    request.onupgradeneeded = () => {
      const db = request.result;
      if (!db.objectStoreNames.contains('drafts')) {
        db.createObjectStore('drafts', { keyPath: 'id' });
      }
    };

    request.onerror = () => {
      reject(request.error);
    };

    request.onblocked = () => {
      rejected = true;
      reject(new Error('数据库升级被其他标签阻挡，请关闭旧连接'));
    };

    request.onsuccess = () => {
      const db = request.result;
      if (rejected) {
        db.close();
        return;
      }
      db.onversionchange = () => {
        db.close();
      };
      resolve(db);
    };
  });
}

export async function transaction(action, mode = 'readonly', abort = false) {
  const db = await openDatabase();

  return new Promise((resolve, reject) => {
    let value;
    let manualAbort = false;
    let actionError = null;
    const tx = db.transaction('drafts', mode);

    tx.oncomplete = () => {
      db.close();
      resolve(value);
    };

    tx.onabort = () => {
      db.close();
      if (manualAbort) {
        reject(new DOMException('事务已主动中止', 'AbortError'));
        return;
      }
      reject(actionError || tx.error || new Error('事务已意外中止'));
    };

    tx.onerror = () => {
      // 交由 tx.onabort 统一关闭连接并拒绝 Promise，避免未处理的重复报错。
    };

    try {
      const request = action(tx.objectStore('drafts'));
      request.onsuccess = () => {
        value = request.result;
      };
      if (abort) {
        manualAbort = true;
        tx.abort();
      }
    } catch (error) {
      actionError = error;
      tx.abort();
    }
  });
}

export function deleteDatabase() {
  return new Promise((resolve, reject) => {
    const request = indexedDB.deleteDatabase(databaseName);
    request.onsuccess = () => resolve();
    request.onerror = () => reject(request.error);
    request.onblocked = () => reject(new Error('仍有旧连接，请关闭后重试'));
  });
}
