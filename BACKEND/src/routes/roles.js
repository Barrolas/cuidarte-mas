const express = require("express");

const { pool } = require("../db");
const { authenticateJWT, authorizeRoles } = require("../middleware/authenticate");

const { sendInternalError } = require("../utils/httpErrors");

const router = express.Router();

router.post("/", authenticateJWT, authorizeRoles(["admin"]), async (req, res) => {
  const { nombre } = req.body;
  try {
    const result = await pool.query(
      "INSERT INTO roles (nombre) VALUES ($1) RETURNING *",
      [nombre]
    );

    await pool.query("INSERT INTO auditoria (usuario_id, accion) VALUES ($1, $2)", [
      req.authUser?.usuarioId || null,
      `ROLES_CREAR: cre? rol ${nombre}`,
    ]);

    res.status(201).json(result.rows[0]);
  } catch (err) {
    sendInternalError(res, err, "Error al crear rol");
  }
});

router.get("/", authenticateJWT, authorizeRoles(["admin"]), async (req, res) => {
  try {
    const result = await pool.query("SELECT * FROM roles ORDER BY id DESC");
    res.json(result.rows);
  } catch (err) {
    sendInternalError(res, err, "Error al listar roles");
  }
});

router.get("/:id", authenticateJWT, authorizeRoles(["admin"]), async (req, res) => {
  try {
    const result = await pool.query("SELECT * FROM roles WHERE id=$1", [req.params.id]);
    if (result.rows.length === 0) return res.status(404).json({ error: "No encontrado" });
    res.json(result.rows[0]);
  } catch (err) {
    sendInternalError(res, err, "Error al obtener rol");
  }
});

router.put("/:id", authenticateJWT, authorizeRoles(["admin"]), async (req, res) => {
  const { nombre } = req.body;
  try {
    const result = await pool.query(
      "UPDATE roles SET nombre=$1 WHERE id=$2 RETURNING *",
      [nombre, req.params.id]
    );
    if (result.rows.length === 0) return res.status(404).json({ error: "No encontrado" });

    await pool.query("INSERT INTO auditoria (usuario_id, accion) VALUES ($1, $2)", [
      req.authUser?.usuarioId || null,
      `ROLES_ACTUALIZAR: actualiz? rol ID ${req.params.id}`,
    ]);

    res.json(result.rows[0]);
  } catch (err) {
    sendInternalError(res, err, "Error al actualizar rol");
  }
});

router.delete("/:id", authenticateJWT, authorizeRoles(["admin"]), async (req, res) => {
  try {
    const result = await pool.query("DELETE FROM roles WHERE id=$1 RETURNING *", [req.params.id]);
    if (result.rows.length === 0) return res.status(404).json({ error: "No encontrado" });

    await pool.query("INSERT INTO auditoria (usuario_id, accion) VALUES ($1, $2)", [
      req.authUser?.usuarioId || null,
      `ROLES_ELIMINAR: elimin? rol ID ${req.params.id}`,
    ]);

    res.json({ deleted: true });
  } catch (err) {
    sendInternalError(res, err, "Error al eliminar rol");
  }
});

module.exports = router;
