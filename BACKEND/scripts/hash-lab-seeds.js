/**
 * Rehashea seeds de laboratorio (admin/medico/paciente) con bcrypt cost 10.
 * Uso en Docker (imagen incluye scripts/):
 *   docker compose exec cuidarteplus-backend-ev node scripts/hash-lab-seeds.js
 * Uso en host (DATABASE_URL hacia Postgres):
 *   node BACKEND/scripts/hash-lab-seeds.js
 *
 * Nota: un volumen limpio con dump-cuidarteplus.sql ya trae hashes; este script
 * sirve para volúmenes antiguos con contraseñas en texto plano.
 */
const bcrypt = require("bcrypt");
const { pool } = require("../src/db");

async function main() {
  const users = [
    ["admin", "admin"],
    ["medico", "medico"],
    ["paciente", "paciente"],
  ];

  for (const [username, plain] of users) {
    const hash = await bcrypt.hash(plain, 10);
    await pool.query(
      "UPDATE usuarios SET contrasena = $1 WHERE nombre_usuario = $2",
      [hash, username]
    );
    console.log(`${username}:${hash}`);
  }

  await pool.end();
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
