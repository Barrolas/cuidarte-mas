const REQUIRED_ENV = "JWT_SECRET";

function getJwtSecret() {
  const secret = process.env[REQUIRED_ENV];
  if (!secret) {
    throw new Error(`Falta variable de entorno requerida: ${REQUIRED_ENV}`);
  }
  return secret;
}

module.exports = {
  getJwtSecret,
};
