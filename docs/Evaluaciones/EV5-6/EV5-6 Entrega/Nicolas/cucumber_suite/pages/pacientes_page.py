from __future__ import annotations

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from .base import BasePage


class PacientesPage(BasePage):
    def open_list(self) -> None:
        self.open("/pacientes")
        self.wait_until_loaded()

    def wait_until_loaded(self) -> None:
        def ready(driver):
            text = driver.find_element(By.TAG_NAME, "body").text
            if "Cargando pacientes" in text:
                return False
            return (
                "Gestión de Pacientes" in text
                or "LISTAR PACIENTES" in text.upper()
                or "RUT" in text
            )

        self.wait.until(ready)
        self.sleep(0.4)

    def assert_table_ready(self) -> str:
        text = self.body_text()
        assert "Gestión de Pacientes" in text or "Pacientes" in text
        markers = ("RUT", "Email", "Teléfono", "LISTAR", "Nombre")
        assert any(m.lower() in text.lower() for m in markers), text[:400]
        return text

    def count_edit_buttons(self) -> int:
        buttons = self.driver.find_elements(
            By.CSS_SELECTOR, '[data-testid^="button-cliente-editar-"]'
        )
        return len(buttons)

    def open_first_edit(self) -> None:
        self.wait.until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, '[data-testid^="button-cliente-editar-"]')
            )
        )
        btn = self.driver.find_elements(
            By.CSS_SELECTOR, '[data-testid^="button-cliente-editar-"]'
        )[0]
        btn.click()
        self.sleep(0.8)

    def assert_edit_form_visible(self) -> str:
        text = self.body_text()
        # Formulario de paciente / edicion
        assert any(
            x in text
            for x in (
                "Editar",
                "Registrar",
                "primer",
                "Primer",
                "RUT",
                "Email",
                "Guardar",
                "Actualizar",
                "Cancelar",
            )
        ), text[:400]
        return text

    def cancel_or_back_if_possible(self) -> None:
        # Intentar botones comunes; si no hay, volver a /pacientes
        candidates = self.driver.find_elements(By.XPATH, "//button[contains(., 'Cancelar') or contains(., 'Volver')]")
        if candidates:
            candidates[0].click()
            self.sleep(0.5)
        else:
            self.open_list()

    def _click_tab(self, label: str) -> None:
        tab = self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, f"//button[@role='tab' and contains(., '{label}')]")
            )
        )
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block:'center'});", tab
        )
        self.driver.execute_script("arguments[0].click();", tab)
        self.sleep(0.9)

    def open_tab_registrar(self) -> None:
        self.open("/pacientes/nuevo")
        self.wait.until(
            lambda d: "Registrar nuevo paciente" in d.find_element(By.TAG_NAME, "body").text
        )

    def _set_formik_input(self, name: str, value: str) -> None:
        """Inputs MUI+Formik en headless no siempre reciben send_keys."""
        self.driver.execute_script(
            """
            const el = document.querySelector('input[name="' + arguments[0] + '"]');
            if (!el) throw new Error('Campo no encontrado: ' + arguments[0]);
            const setter = Object.getOwnPropertyDescriptor(
                window.HTMLInputElement.prototype, 'value'
            ).set;
            setter.call(el, arguments[1]);
            el.dispatchEvent(new Event('input', { bubbles: true }));
            el.dispatchEvent(new Event('change', { bubbles: true }));
            el.dispatchEvent(new Event('blur', { bubbles: true }));
            """,
            name,
            value,
        )

    def fill_minimal_create_form(self, data: dict[str, str]) -> None:
        fields = {
            "rut": data["rut"],
            "primer_nombre": data["primer_nombre"],
            "apellido_paterno": data["apellido_paterno"],
            "fecha_nacimiento": data["fecha_nacimiento"],
            "email": data["email"],
        }
        for name, value in fields.items():
            self._set_formik_input(name, value)
        self._select_sexo(data.get("sexo", "M"))
        tel = data.get("telefono")
        if tel:
            self._set_formik_input("telefono", tel)

    def _select_sexo(self, value: str) -> None:
        """MUI Select + Formik: en headless el menú no siempre abre; usar input nativo."""
        self.wait.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'input[name="sexo"]'))
        )
        self.driver.execute_script(
            """
            const inp = document.querySelector('input[name="sexo"]');
            if (!inp) throw new Error('input sexo no encontrado');
            const setter = Object.getOwnPropertyDescriptor(
                window.HTMLInputElement.prototype, 'value'
            ).set;
            setter.call(inp, arguments[0]);
            inp.dispatchEvent(new Event('input', { bubbles: true }));
            inp.dispatchEvent(new Event('change', { bubbles: true }));
            """,
            value,
        )
        cb = self.driver.find_element(By.ID, "mui-component-select-sexo")
        label = {"M": "Masculino", "F": "Femenino", "O": "Otro"}[value]
        self.wait.until(lambda _: label in cb.text)
        self.sleep(0.15)

    def submit_create_patient(self) -> None:
        self.wait.until(
            EC.presence_of_element_located(
                (By.XPATH, "//button[@type='submit' and contains(., 'Registrar Paciente')]")
            )
        )
        self.driver.execute_script(
            "const f = document.querySelector('form');"
            "if (f) f.requestSubmit();"
        )
        self.sleep(1.5)

    def wait_create_success(self) -> str:
        def done(driver):
            text = driver.find_element(By.TAG_NAME, "body").text.lower()
            toast_txt = " ".join(
                t.text.lower()
                for t in driver.find_elements(By.CSS_SELECTOR, "[data-sonner-toast]")
            )
            url = driver.current_url.lower()
            return (
                "registrado exitosamente" in text
                or "registrado exitosamente" in toast_txt
                or "actualizado exitosamente" in text
                or "listar pacientes" in text
                or (url.endswith("/pacientes") and "gestión de pacientes" in text)
            )

        self.wait.until(done)
        return self.body_text()

    def open_tab_listar(self) -> None:
        self._click_tab("Listar Pacientes")
        self.sleep(1.0)
        self.wait_until_loaded()

    def assert_table_contains(self, marker: str) -> None:
        self.wait_until_loaded()
        text = self.body_text()
        assert marker in text, f"No aparece «{marker}» en listado: {text[:500]}"
