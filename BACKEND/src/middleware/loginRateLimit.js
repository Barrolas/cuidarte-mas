const DEFAULT_WINDOW_MS = Number(process.env.LOCKOUT_WINDOW_MS || 15 * 60 * 1000);
const DEFAULT_MAX_ATTEMPTS = Number(process.env.LOCKOUT_MAX_ATTEMPTS || 5);

const attempts = new Map();

function buildKey(req) {
  return `${req.ip || "unknown"}:${req.body?.nombre_usuario || "anon"}`;
}

function cleanupEntry(entry, now) {
  if (!entry) return null;
  if (entry.lockUntil && entry.lockUntil <= now) {
    entry.lockUntil = 0;
    entry.count = 0;
  }
  if (entry.firstAttemptAt && now - entry.firstAttemptAt > DEFAULT_WINDOW_MS) {
    entry.firstAttemptAt = now;
    entry.count = 0;
  }
  return entry;
}

function getEntry(key, now) {
  const current = cleanupEntry(attempts.get(key), now);
  if (current) return current;
  const fresh = { count: 0, firstAttemptAt: now, lockUntil: 0 };
  attempts.set(key, fresh);
  return fresh;
}

function loginRateLimit(req, res, next) {
  const now = Date.now();
  const key = buildKey(req);
  const entry = getEntry(key, now);
  if (entry.lockUntil && entry.lockUntil > now) {
    return res.status(429).json({
      error: "Demasiados intentos",
      glosa: "Cuenta temporalmente bloqueada. Intente nuevamente más tarde.",
    });
  }
  req.loginRateLimitKey = key;
  next();
}

function registerLoginFailure(key) {
  const now = Date.now();
  const entry = getEntry(key, now);
  entry.count += 1;
  if (entry.count >= DEFAULT_MAX_ATTEMPTS) {
    entry.lockUntil = now + DEFAULT_WINDOW_MS;
  }
  attempts.set(key, entry);
}

function registerLoginSuccess(key) {
  attempts.delete(key);
}

function resetLoginRateLimit() {
  attempts.clear();
}

module.exports = {
  loginRateLimit,
  registerLoginFailure,
  registerLoginSuccess,
  resetLoginRateLimit,
};
