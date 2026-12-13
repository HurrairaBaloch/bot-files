// ByteCode Media demo: JWT vs session logout. Real, runnable. node server.js
const express = require('express');
const session = require('express-session');
const jwt = require('jsonwebtoken');
const crypto = require('crypto');
const app = express();
app.use(express.json());
const SECRET = 'demo-secret';
const users = { alice: { tokenVersion: 0 } };
const denylist = new Set(); // in production: Redis SET jti with TTL = token exp

// 1) Stateless JWT: verified only by signature + exp
app.post('/jwt/login', (req, res) => {
  res.json({ token: jwt.sign({ sub: 'alice' }, SECRET, { expiresIn: '1h' }) });
});
app.post('/jwt/logout', (req, res) => res.json({ ok: true })); // client deletes token. Server: nothing to do
app.get('/jwt/me', (req, res) => {
  try { const p = jwt.verify(req.headers.authorization.split(' ')[1], SECRET); res.json({ user: p.sub }); }
  catch { res.status(401).json({ error: 'unauthorized' }); }
});

// 2) Server-side session
app.use('/session', session({ secret: SECRET, resave: false, saveUninitialized: false }));
app.post('/session/login', (req, res) => { req.session.user = 'alice'; res.json({ ok: true }); });
app.post('/session/logout', (req, res) => req.session.destroy(() => res.json({ ok: true })));
app.get('/session/me', (req, res) => req.session.user ? res.json({ user: req.session.user }) : res.status(401).json({ error: 'unauthorized' }));

// 3) Fixed JWT: jti denylist + tokenVersion
app.post('/fixed/login', (req, res) => {
  const u = users.alice;
  res.json({ token: jwt.sign({ sub: 'alice', jti: crypto.randomUUID(), ver: u.tokenVersion }, SECRET, { expiresIn: '15m' }) });
});
function auth(req, res, next) {
  try {
    const p = jwt.verify(req.headers.authorization.split(' ')[1], SECRET);
    if (denylist.has(p.jti) || p.ver !== users[p.sub].tokenVersion) throw new Error('revoked');
    req.jwt = p; next();
  } catch { res.status(401).json({ error: 'unauthorized' }); }
}
app.post('/fixed/logout', auth, (req, res) => { denylist.add(req.jwt.jti); res.json({ ok: true }); });
app.post('/fixed/logout-all', auth, (req, res) => { users.alice.tokenVersion++; res.json({ ok: true }); });
app.get('/fixed/me', auth, (req, res) => res.json({ user: req.jwt.sub }));
app.listen(3000, () => console.log('listening on :3000'));
