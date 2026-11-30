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
