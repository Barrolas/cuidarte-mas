from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from .base import BasePage


class RegisterPage(BasePage):
    USER = (By.CSS_SELECTOR, '[data-testid="input-registro-nombre-usuario"]')
    EMAIL = (By.CSS_SELECTOR, '[data-testid="input-registro-correo"]')
    PASS_FIELD = (By.CSS_SELECTOR, '[data-testid="input-registro-password"]')
    SUBMIT = (By.CSS_SELECTOR, '[data-testid="button-registro-crear-cuenta"]')

    def open_register(self) -> None:
        self.open("/registro")
        self.wait.until(EC.presence_of_element_located(self.USER))

    def fill_and_submit(
        self, usuario: str, correo: str, password: str, rut: str = ""
    ) -> None:
        self.driver.find_element(*self.USER).clear()
        self.driver.find_element(*self.USER).send_keys(usuario)
        self.driver.find_element(*self.EMAIL).clear()
        self.driver.find_element(*self.EMAIL).send_keys(correo)
        if rut:
            rut_el = self.driver.find_elements(
                By.CSS_SELECTOR, '[data-testid="input-registro-rut"]'
            )
            if rut_el:
                rut_el[0].clear()
                rut_el[0].send_keys(rut)
        pwd = self.driver.find_element(*self.PASS_FIELD)
        pwd.clear()
        pwd.send_keys(password)
        self.driver.find_element(*self.SUBMIT).click()
        self.sleep(1.2)

    def wait_success_or_login_redirect(self) -> str:
        def done(driver):
            url = driver.current_url
            text = driver.find_element(By.TAG_NAME, "body").text.lower()
            return (
                "/login" in url
                or "cuenta creada" in text
                or "exitosamente" in text
                or "inicia sesión" in text
            )

        self.wait.until(done)
        return self.body_text()