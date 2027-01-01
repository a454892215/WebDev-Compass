// Zero-dependency teaching fixture: local resources, controlled delays, and HTTP cache.
import { createServer } from 'node:http';
import { readFile, realpath } from 'node:fs/promises';
import { resolve, sep, extname } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = resolve(fileURLToPath(new URL('../../../../', import.meta.url)));
const port = Number(process.env.BROWSER_LAB_PORT || 4192);
const counters = new Map();

const MIME_TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.md': 'text/plain; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.json': 'application/json; charset=utf-8',
};

function send(res, status, body, headers = {}) {
  res.writeHead(status, {
    'Content-Type': 'application/json; charset=utf-8',
    'Cache-Control': 'no-store',
    ...headers,
  });
  res.end(body);
}

const server = createServer(async (req, res) => {
  try {
    if (!['GET', 'HEAD'].includes(req.method)) {
      return send(res, 405, '{"error":"GET/HEAD only"}');
    }

    const url = new URL(req.url, 'http://127.0.0.1');

    if (url.pathname === '/favicon.ico') {
      return send(res, 204, '');
    }

    // Deterministic HTTP caching fixture for 2.2.8 (fresh vs conditional 304)
    if (
      url.pathname === '/browser-fixture/cache' ||
      url.pathname === '/browser-fixture/cache-stats'
    ) {
      const mode = url.searchParams.get('mode');
      const key = (url.searchParams.get('key') || 'demo').slice(0, 100);
      const id = `${mode}:${key}`;

      if (url.pathname.endsWith('cache-stats')) {
        return send(res, 200, JSON.stringify({ statuses: counters.get(id) || [] }));
      }

      if (!['fresh', 'validate'].includes(mode)) {
        return send(res, 400, '{"error":"unknown mode"}');
      }

      const etag = '"stage2-v1"';
      const isNotModified =
        mode === 'validate' && req.headers['if-none-match'] === etag;
      const status = isNotModified ? 304 : 200;

      const counts = counters.get(id) || [];
      counts.push(status);
      counters.set(id, counts);
      if (counters.size > 1000) {
        counters.delete(counters.keys().next().value);
      }

      const headers = {
        'Cache-Control':
          mode === 'fresh' ? 'private, max-age=60' : 'private, no-cache',
        ETag: etag,
        'Last-Modified': 'Mon, 23 Nov 2026 00:00:00 GMT',
      };

      const payload =
        status === 304
          ? ''
          : JSON.stringify({ mode, version: 1, request: counts.length });

      return send(res, status, payload, headers);
    }

    let decoded = decodeURIComponent(url.pathname);
    if (decoded === '/') {
      decoded =
        '/learning/2-examples/02-javascript-browser/2.2-browser-internals/2.2.1.gpu-demo.html';
    }

    // Reject hidden files/directories (e.g. /.git/config)
    if (decoded.split('/').some((segment) => segment.startsWith('.'))) {
      return send(res, 403, '{"error":"hidden path"}');
    }

    const file = resolve(root, '.' + decoded);
    const contentType = MIME_TYPES[extname(file)];
    if (!file.startsWith(root + sep) || !contentType) {
      return send(res, 403, '{"error":"outside allowed resources"}');
    }

    const actual = await realpath(file);
    const escapesRoot = !actual.startsWith(root + sep);
    const hasHiddenSegment = actual
      .slice(root.length)
      .split(sep)
      .some((segment) => segment.startsWith('.'));

    if (escapesRoot || hasHiddenSegment) {
      return send(res, 403, '{"error":"outside allowed resources"}');
    }

    const body = req.method === 'HEAD' ? '' : await readFile(actual);
    const delay = Math.min(
      400,
      Math.max(0, Number(url.searchParams.get('delay')) || 0),
    );

    if (delay > 0) {
      setTimeout(() => {
        if (!res.destroyed) {
          send(res, 200, body, { 'Content-Type': contentType });
        }
      }, delay);
    } else {
      send(res, 200, body, { 'Content-Type': contentType });
    }
  } catch (error) {
    const status = error.code === 'ENOENT' ? 404 : 400;
    send(res, status, '{"error":"resource unavailable"}');
  }
});

server.listen(port, '127.0.0.1', () => {
  console.log(`Browser lab http://127.0.0.1:${port}/`);
});
