const express = require("express");

const { pool } = require("../db");
const { authenticateJWT, authorizeRoles, getUserRoles } = require("../middleware/authenticate");

const router = express.Router();

router.post("/", authenticateJWT, authorizeRoles(["admin"]), async (req, res) => {
  const { accion, detalles } = req.body;
  try {
    const actionText = detalles ? `${accion}: ${detalles}` : accion;
    const result = await pool.query(
      "INSERT INTO auditoria (usuario_id, accion) VALUES ($1, $2) RETURNING *",
      [req.authUser?.usuarioId || null, actionText]
    );
    res.status(201).json(result.rows[0]);
  } catch (err) {
    console.error(err);
    res.status(500).json({
      error: "Error al registrar log",
      glosa: err.message || err.toString(),
    });
  }
});

router.get("/", authenticateJWT, async (req, res) => {
  try {
    let result;

    if (req.authUser.empresaId) {
      result = await pool.query(
        `SELECT a.*, u.nombre_usuario
         FROM auditoria a
         INNER JOIN usuarios u ON u.id = a.usuario_id
         INNER JOIN empresa_usuarios eu ON eu.usuario_id = u.id
         WHERE eu.empresa_id = $1
         ORDER BY a.id DESC`,
        [req.authUser.empresaId]
      );
    } else {
      const userRoles = await getUserRoles(req.authUser.usuarioId);
      const isAdmin = userRoles.includes("admin");
      if (!isAdmin) {
        return res.status(403).json({
          error: "No autorizado",
          glosa: "Solo los administradores pueden ver los registros de auditor?a",
        });
      }

      result = await pool.query(
        `SELECT a.*, u.nombre_usuario
         FROM auditoria a
         LEFT JOIN usuarios u ON u.id = a.usuario_id
         ORDER BY a.id DESC`
      );
    }

    res.json(result.rows);
  } catch (err) {
    console.error(err);
    res.status(500).json({
      error: "Error al listar logs",
      glosa: err.message || err.toString(),
    });
  }
});

module.exports = router;
