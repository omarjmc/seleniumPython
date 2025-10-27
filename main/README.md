# Selenium + Python (ejemplo)

Proyecto mínimo de ejemplo que muestra cómo usar Selenium con pytest y webdriver-manager.

Estructura:

- `tests/` - tests pytest con Selenium
- `requirements.txt` - dependencias

Uso rápido (PowerShell):

```powershell
cd C:\Users\Dell\OneDrive\Desktop\seleniumPython\main
# (opcional) python -m venv .venv
# .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest -q
```

Notas:
- Si PowerShell bloquea la activación del venv, ejecutar `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned -Force` una vez.
- `webdriver-manager` descargará el ChromeDriver apropiado si tienes Chrome instalado.
