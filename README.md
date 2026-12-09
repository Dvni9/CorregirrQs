# CorregirrQs

Herramienta de escritorio en Python para la revisión, validación y corrección automatizada de cuestionarios y archivos de datos.

> **Categoría:** Automatización de Datos · Escritorio Windows  
> **Stack principal:** Python 3 · PyInstaller  
> **Autor:** Daniel San Miguel López  
> **Portfolio:** https://danielsanmiguel.vercel.app

---

## 1. Funcionalidades principales

1. **Corrección automatizada:**
   - Procesamiento rápido de ficheros de respuestas/cuestionarios evitando errores manuales repetitivos.
   - Empaquetado con icono propio (`Corregir_Qs.ico`) y especificación `corregir_qs.spec` para distribución en Windows.

---

## 2. Arquitectura del repositorio

```text
CorregirrQs/
├── .gitignore
├── Corregir_Qs.ico
├── corregir_qs.py
└── corregir_qs.spec
```

---

## 3. Puesta en marcha

```bash
# Clonar el repositorio
git clone https://github.com/Dvni9/CorregirrQs.git
cd CorregirrQs

# Ejecutar
python corregir_qs.py
```

### Compilación de ejecutable

```bash
pyinstaller corregir_qs.spec
```

---

## 4. Tecnologías utilizadas

| Capa | Tecnología | Uso |
|---|---|---|
| Lenguaje | Python 3 | Motor de corrección y validación |
| Distribución | PyInstaller | Compilación a ejecutable Windows |
