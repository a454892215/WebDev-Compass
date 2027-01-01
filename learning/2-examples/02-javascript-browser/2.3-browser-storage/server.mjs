// Loopback-only teaching server. Reads repository resources; modifies only demo Cookie names.
import { createServer } from 'node:http';
import { readFile, realpath } from 'node:fs/promises';
import { resolve, extname, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = resolve(fileURLToPath(new URL('../../../../', import.meta.url)));
const port = Number(process.env.STORAGE_PORT || 4193);

const mimeTypes = {
  '.html': 'text/html; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.md': 'text/plain; charset=utf-8',
  '.svg': 'image/svg+xml',
};

function sendJson(res, status, value, headers = {}) {
  res.writeHead(status, {
    'Content-Type': 'application/json; charset=utf-8',
    'Cache-Control': 'no-store',
    ...headers,
  });
  res.end(JSON.stringify(value));
}

function handleCookieApi(req, res, pathname) {
  const action = pathname.slice('/storage-api/cookies'.length);

  if ((action === '/set' || action === '/clear') && req.method === 'POST') {
    const value = action === '/set' ? 'demo' : '';
    const maxAge = action === '/set' ? 600 : 0;
    sendJson(
      res,
      200,
      { demoOnly: true },
      {
        'Set-Cookie': [
          `stage2_visible=${value}; Path=/; Max-Age=${maxAge}; SameSite=Lax`,
          `stage2_http=${value}; Path=/; Max-Age=${maxAge}; SameSite=Lax; HttpOnly`,
        ],
      },
    );
    return;
  }

  if (action === '' && req.method === 'GET') {
    const cookies = new Map(
      (req.headers.cookie || '')
        .split(';')
        .map((pair) => pair.trim().split('=')),
    );
    sendJson(res, 200, {
      receivedVisible: cookies.get('stage2_visible') === 'demo',
      receivedHttpOnly: cookies.get('stage2_http') === 'demo',
      scope: '本机HTTP教学；Secure与真实跨站SameSite未实测',
    });
    return;
  }

  sendJson(res, 405, { error: 'unsupported demo action/method' });
}

const server = createServer(async (req, res) => {
  try {
    const url = new URL(req.url, 'http://127.0.0.1');

    if (url.pathname.startsWith('/storage-api/cookies')) {
      handleCookieApi(req, res, url.pathname);
      return;
    }

    if (!['GET', 'HEAD'].includes(req.method)) {
      sendJson(res, 405, { error: 'GET/HEAD only' });
      return;
    }

    if (url.pathname === '/favicon.ico') {
      res.writeHead(204);
      res.end();
      return;
    }

    const decoded = decodeURIComponent(url.pathname);
    if (decoded.split('/').some((part) => part.startsWith('.'))) {
      sendJson(res, 403, { error: 'hidden path' });
      return;
    }

    const pathname =
      decoded === '/'
        ? '/learning/2-examples/02-javascript-browser/2.3-browser-storage/2.3.1.localstorage-demo.html'
        : decoded;
    const file = resolve(root, `.${pathname}`);
    const actual = await realpath(file);

    const isInsideRoot = actual.startsWith(root + sep);
    const hasHiddenSegment = actual
      .slice(root.length)
      .split(sep)
      .some((part) => part.startsWith('.'));
    const contentType = mimeTypes[extname(actual)];

    if (!isInsideRoot || hasHiddenSegment || !contentType) {
      sendJson(res, 403, { error: 'outside supported teaching resources' });
      return;
    }

    const body = await readFile(actual);
    res.writeHead(200, {
      'Content-Type': contentType,
      'Cache-Control': 'no-store',
    });
    res.end(req.method === 'HEAD' ? undefined : body);
  } catch (error) {
    sendJson(res, error.code === 'ENOENT' ? 404 : 400, {
      error: '教学资源不可用',
    });
  }
});

server.listen(port, '127.0.0.1', () => {
  console.log(`Storage/API lab: ${port}`);
});
