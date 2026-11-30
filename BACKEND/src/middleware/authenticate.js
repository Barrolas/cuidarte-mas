const crypto = require("crypto");
const jwt = require("jsonwebtoken");

const { pool } = require("../db");
const { getJwtSecret } = require("../config/jwt");

function extractBearerToken(req) {
  const auth = req.headers.authorization || "";
  if (!auth.startsWith("Bearer ")) return null;
  return auth.substring(7);
}

function hashToken(token) {
  return crypto.createHash("sha256").update(token).digest("hex");
}

async function isTokenRevoked(token) {
  const tokenHash = hashToken(token);
  await pool.query("DELETE FROM token_revocados WHERE exp <= NOW()");
  const result = await pool.query(
    "SELECT 1 FROM token_revocados WHERE token_hash = $1 LIMIT 1",
    [tokenHash]
  );
  return result.rows.length > 0;
}

async function getUserFromAuthHeader(req) {
  const token = extractBearerToken(req);
  if (!token) return null;
  try {
    if (await isTokenRevoked(token)) {
      return null;
    }
    return jwt.verify(token, getJwtSecret());
  } catch {
    return null;
  }
}

async function authenticateJWT(req, res, next) {
  const authUser = await getUserFromAuthHeader(req);
  if (!authUser) {
    return res.status(401).json({
      error: "No autorizado",
      glosa: "Token inválido",
    });
  }
  req.authUser = authUser;
  next();
}

async function getUserRoles(usuarioId) {
  const result = await pool.query(
    `SELECT r.nombre
     FROM usuario_roles ur
     JOIN roles r ON r.id = ur.rol_id
     WHERE ur.usuario_id = $1`,
    [usuarioId]
  );
  return result.rows.map((r) => r.nombre);
}

function authorizeRoles(allowedRoles) {
  return async (req, res, next) => {
    const authUser = req.authUser || (await getUserFromAuthHeader(req));
    if (!authUser) {
      return res.status(401).json({
        error: "No autorizado",
        glosa: "Token inválido",
      });
    }
    const userRoles = await getUserRoles(authUser.usuarioId);
    const hasRole = allowedRoles.some((role) => userRoles.includes(role));
    if (!hasRole) {
      return res.status(403).json({
        error: "No autorizado",
        glosa: "No tiene permisos para realizar esta acción",
      });
    }
    req.authUser = authUser;
    req.userRoles = userRoles;
    next();
  };
}

module.exports = {
  authenticateJWT,
  authorizeRoles,
  extractBearerToken,
  getUserFromAuthHeader,
  getUserRoles,
  hashToken,
  isTokenRevoked,
};
