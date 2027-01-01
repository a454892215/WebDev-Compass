const id = document.body.dataset.lesson;
const output = document.querySelector('#output');

function show(value, state = 'success') {
  output.textContent =
    typeof value === 'string' ? value : JSON.stringify(value, null, 2);
  output.dataset.state = state;
}

function setObserverStatus(label, status) {
  const badge = document.querySelector('#observer-status');
  if (!badge) return;
  badge.textContent = `状态：${label}`;
  badge.dataset.status = status;
}

function on(selector, fn) {
  document.querySelector(selector).addEventListener('click', () => {
    Promise.resolve()
      .then(fn)
      .catch((error) => show(error.message, 'error'));
  });
}

let cleanup = () => {};

if (id === '2.4.1') {
  const root = document.querySelector('#viewport');
  const target = document.querySelector('#target');
  let count = 0;
  let observer;

  on('#start', () => {
    observer?.disconnect();
    if (!('IntersectionObserver' in window)) {
      setObserverStatus('不支持', 'fallback');
      show('不支持，内容仍可手动访问。', 'fallback');
      return;
    }
    observer = new IntersectionObserver(
      (entries) => {
        count++;
        show({
          count,
          intersecting: entries[0].isIntersecting,
          ratio: Math.round(entries[0].intersectionRatio * 100) / 100,
        });
      },
      { root, threshold: [0, 0.5, 1] },
    );
    observer.observe(target);
    setObserverStatus('观察中', 'active');
  });

  on('#scroll', () => {
    root.scrollTop = root.scrollHeight;
  });

  on('#top', () => {
    root.scrollTop = 0;
  });

  on('#stop', () => {
    observer?.disconnect();
    observer = undefined;
    setObserverStatus('已断开', 'stopped');
    show({ stopped: true, count });
  });

  cleanup = () => {
    observer?.disconnect();
    observer = undefined;
  };
} else if (id === '2.4.2') {
  const panel = document.querySelector('#panel');
  const widthInput = document.querySelector('#width');
  const widthLabel = document.querySelector('#width-value');
  let observer;
  let count = 0;

  on('#start', () => {
    observer?.disconnect();
    if (!('ResizeObserver' in window)) {
      setObserverStatus('不支持', 'fallback');
      show('不支持，按CSS布局继续阅读。', 'fallback');
      return;
    }
    observer = new ResizeObserver((entries) => {
      count++;
      show({
        count,
        width: Math.round(entries[0].contentRect.width),
      });
    });
    observer.observe(panel);
    setObserverStatus('观察中', 'active');
  });

  widthInput.addEventListener('input', (event) => {
    const nextWidth = event.target.value;
    panel.style.width = `${nextWidth}px`;
    if (widthLabel) {
      widthLabel.textContent = `${nextWidth}px（border-box）`;
    }
  });

  on('#stop', () => {
    observer?.disconnect();
    observer = undefined;
    setObserverStatus('已断开', 'stopped');
    show({ stopped: true, count });
  });

  cleanup = () => {
    observer?.disconnect();
    observer = undefined;
  };
} else if (id === '2.4.3') {
  const watched = document.querySelector('#watched');
  let observer;
  let count = 0;

  on('#start', () => {
    observer?.disconnect();
    observer = new MutationObserver((records) => {
      count++;
      show({ count, types: records.map((record) => record.type) });
    });
    observer.observe(watched, {
      childList: true,
      attributes: true,
      attributeFilter: ['data-state'],
    });
    setObserverStatus('观察中', 'active');
    show('观察已启动；修改DOM后异步回调。');
  });

  on('#add', () => {
    const p = document.createElement('p');
    p.textContent = '新增阅读项';
    watched.append(p);
  });

  on('#attribute', () => {
    watched.dataset.state =
      watched.dataset.state === 'ready' ? 'changed' : 'ready';
  });

  on('#stop', () => {
    observer?.disconnect();
    observer = undefined;
    setObserverStatus('已断开', 'stopped');
    show({ stopped: true, count });
  });

  cleanup = () => {
    observer?.disconnect();
    observer = undefined;
  };
} else if (id === '2.4.4') {
  on('#locate', () => {
    if (!isSecureContext || !navigator.geolocation) {
      show('定位不可用，请手工选择地区。', 'fallback');
      return;
    }
    show('正在请求位置，仅本页显示，不保存或上传。', 'loading');
    navigator.geolocation.getCurrentPosition(
      (position) => {
        show({
          latitude: position.coords.latitude,
          longitude: position.coords.longitude,
          accuracy: position.coords.accuracy,
          scope: '仅当前页面；QA使用虚拟位置',
        });
      },
      (error) => {
        show(
          {
            code: error.code,
            message: '定位失败，请手工选择地区。',
          },
          'error',
        );
      },
      { timeout: 5000, maximumAge: 0, enableHighAccuracy: false },
    );
  });
} else if (id === '2.4.5') {
  on('#copy', async () => {
    const text = 'WebDev Compass：仅测试复制文本';
    try {
      const writer =
        window.__stage2ClipboardWriter ??
        (navigator.clipboard?.writeText
          ? (value) => navigator.clipboard.writeText(value)
          : null);
      if (!isSecureContext || !writer) {
        throw new Error('unavailable');
      }
      await writer(text);
      show('写入成功；QA适配器不代表系统剪贴板实测。');
    } catch {
      show('复制未完成，请手动选择下面文本。', 'fallback');
    }
  });
} else if (id === '2.4.6') {
  const fileInput = document.querySelector('#file');
  const preview = document.querySelector('#preview');
  let readRevision = 0;

  fileInput.addEventListener('change', async (event) => {
    const own = ++readRevision;
    const file = event.target.files[0];

    if (!file) {
      preview.textContent = '尚未读取';
      show('未选择文件。', 'empty');
      return;
    }

    try {
      if (file.size > 64 * 1024) {
        throw new Error('超过64KiB');
      }
      const text = await file.text();
      if (own !== readRevision) {
        return;
      }
      preview.textContent = text;
      show({ name: file.name, size: file.size, uploaded: false });
    } catch (error) {
      if (own !== readRevision) {
        return;
      }
      preview.textContent = '未读取';
      show(error.message, 'error');
    }
  });

  const clearButton = document.querySelector('#clear-file');
  if (clearButton) {
    on('#clear-file', () => {
      readRevision++;
      fileInput.value = '';
      preview.textContent = '尚未读取';
      show('已清空文件选择与预览。', 'empty');
    });
  }

  cleanup = () => {
    readRevision++;
  };
} else if (id === '2.4.7') {
  const view = document.querySelector('#view');
  const knownPages = ['home', 'notes'];

  function readPage() {
    const page = new URL(location.href).searchParams.get('page') || 'home';
    return knownPages.includes(page) ? page : null;
  }

  function render(extra = {}) {
    const page = readPage();
    view.textContent = page
      ? page === 'home'
        ? '首页'
        : '笔记页'
      : '未知条件，展示首页';
    show({ page: page ?? 'home', source: 'URL', ...extra });
  }

  history.replaceState({ page: readPage() ?? 'home' }, '', location.href);

  document.querySelector('#routes').addEventListener('click', (event) => {
    const link = event.target.closest('a[data-page]');
    if (
      !link ||
      event.button !== 0 ||
      event.metaKey ||
      event.ctrlKey ||
      event.shiftKey ||
      event.altKey
    ) {
      return;
    }
    event.preventDefault();
    const currentPage = readPage() ?? 'home';
    if (link.dataset.page === currentPage) {
      render({ duplicatePushSkipped: true });
      return;
    }
    history.pushState({ page: link.dataset.page }, '', link.href);
    render();
  });

  const onPopState = () => render();
  addEventListener('popstate', onPopState);
  cleanup = (event) => {
    // 从前进后退缓存恢复时，浏览器会继续使用当前文档和监听器。
    if (!event.persisted) removeEventListener('popstate', onPopState);
  };
  render();
} else if (id === '2.4.8') {
  let worker;
  let revision = 0;

  const stop = () => {
    worker?.terminate();
    worker = undefined;
    revision++;
  };

  on('#compute', () => {
    stop();
    if (!('Worker' in window)) {
      show('Worker不可用，保留列表。', 'fallback');
      return;
    }

    const tokens = document.querySelector('#values').value.split(',');
    const values = tokens.map((token) => Number(token.trim()));
    if (
      tokens.some((token) => !token.trim()) ||
      values.some((num) => !Number.isFinite(num))
    ) {
      throw new Error('请输入逗号分隔的有限数字');
    }

    const own = revision;
    worker = new Worker(new URL('./worker.mjs', import.meta.url), {
      type: 'module',
    });

    worker.onmessage = ({ data }) => {
      if (own !== revision) return;
      if (data.error) {
        show(data.error, 'error');
        stop();
        return;
      }
      if (data.requestId !== own || !Number.isFinite(data.total)) {
        show('响应协议无效', 'error');
        stop();
        return;
      }
      show(data);
      worker?.terminate();
      worker = undefined;
    };

    worker.onerror = (event) => {
      event.preventDefault();
      show('Worker错误；页面仍可操作。', 'error');
      stop();
    };

    worker.onmessageerror = () => {
      show('Worker消息无法解码。', 'error');
      stop();
    };

    worker.postMessage({ requestId: own, values });
    show('计算中', 'loading');
  });

  on('#stop', () => {
    stop();
    show('已终止Worker。', 'cancelled');
  });

  cleanup = stop;
} else if (id === '2.4.9') {
  function capability() {
    const api = window.__stage2Notification ?? window.Notification;
    return { api, available: isSecureContext && Boolean(api) };
  }

  on('#inspect', () => {
    const { api, available } = capability();
    show({
      available,
      permission: available ? api.permission : 'unavailable',
      sent: false,
    });
  });

  on('#request', async () => {
    const { api, available } = capability();
    if (!available) {
      show('使用站内提示；通知不可用。', 'fallback');
      return;
    }
    if (api.permission === 'denied') {
      show('已拒绝，保留站内提示，不反复请求。', 'fallback');
      return;
    }
    const permission = await api.requestPermission();
    show({
      permission,
      sent: false,
      message: '本例不创建OS通知；站内提示始终保留。',
    });
  });
}

addEventListener('pagehide', (event) => cleanup(event));
