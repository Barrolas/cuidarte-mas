const { Pool } = require("pg");
require("dotenv").config();

function getDatabaseUrl() {
  const connectionString = process.env.DATABASE_URL;
  if (!connectionString) {
    throw new Error(
      "Falta variable de entorno requerida: DATABASE_URL (no hay contraseña por defecto)"
    );
  }

  let parsed;
  try {
    parsed = new URL(connectionString);
  } catch {
    throw new Error("DATABASE_URL no es una URL de conexión válida");
  }

  if (!parsed.password) {
    throw new Error(
      "Falta la contraseña de la base de datos en DATABASE_URL (no hay valor por defecto)"
    );
  }

  return connectionString;
}

const pool = new Pool({ connectionString: getDatabaseUrl() });

module.exports = { pool };
