# dl-2025-correo-talleres

Automatización para **enviar correos logísticos y de confirmación** a facilitadores de **Talleres e Inmersiones** del evento **Deeper Learning Latam 2025**.

Este proyecto contiene:
- Bases de datos en Excel con la programación y datos de contacto de talleres e inmersiones.
- Plantillas en Word (`.docx`) con los textos de correo logístico.
- Scripts de Python (`correo1.py`, `correo2.py`) para personalizar y enviar los correos a cada facilitador.

---

## Estructura del proyecto

```
Correo_Talleres/
├── Correo logístico_Inmersiones (doble).docx
├── Correo_Inmersiones_Sencillo.docx
├── Deeper learning eventos.xlsx
├── Inmersiones_sencillo.xlsx
├── Inmersiones_sencillo2.xlsx
├── inmersiones_doble.xlsx
├── inmersiones_doble2.xlsx
├── Talleres.xlsx
├── Talleres_dia_uno.xlsx
├── Talleres_dia_dos.xlsx
├── correo1.py     # Envía correos a facilitadores de Inmersiones
├── correo2.py     # Envía correos a facilitadores de Talleres
```

---

## Requisitos

- Python 3.10+
- Paquetes necesarios:
  - `pandas`
  - `openpyxl`

Instalar con:
```bash
pip install pandas openpyxl
```

---

## Uso

### 1) Configuración previa
- Cada archivo Excel contiene la hoja `Inmersiones_seguimiento` o `Talleres_seguimiento`.
- Columnas relevantes:
  - **Nombre**
  - **Correo**
  - **Título / Titulo**
  - **Día**
  - **Hora**
  - **Salón**
  - **Sede**

Los scripts validan que la columna **Correo** no esté vacía y personalizan el mensaje para cada facilitador.

### 2) Enviar correos de Inmersiones
En `correo1.py` se define:
```python
archivo = "Inmersiones_sencillo.xlsx"
sheet_name = "Inmersiones_seguimiento"
```

Ejecutar:
```bash
python correo1.py
```

El script enviará a cada persona de la base un correo con:
- Nombre personalizado.
- Título de la inmersión.
- Día, hora, salón y sede.

### 3) Enviar correos de Talleres
En `correo2.py` se define:
```python
archivo = "Talleres.xlsx"
sheet_name = "Talleres_seguimiento"
```

Ejecutar:
```bash
python correo2.py
```

Cada participante recibirá el correo con la información logística del taller.

---

## Configuración de correo

Los scripts usan **SMTP Gmail (SSL 465)**.

Debes configurar:
```python
sender_email = "tu_correo@gmail.com"
password = "tu_contraseña_app"
```

⚠️ Recomendado: usar un archivo `.env` o variables de entorno en lugar de escribir la contraseña en el código.

Ejemplo `.env`:
```
SENDER_EMAIL=tu_correo@gmail.com
APP_PASSWORD=tu_contraseña_de_aplicación
```

---

## Buenas prácticas

- Realizar una **prueba previa** con pocos registros.
- Verificar que todos los correos en Excel sean válidos.
- Revisar que las fechas y sedes sean correctas antes del envío.
- Gmail tiene límites de envío: usa pausas entre correos si la lista es grande.

---

## Roadmap

- [ ] Unificar ambos scripts en un CLI único (`cli.py`) con subcomandos `inmersiones` y `talleres`.
- [ ] Integrar configuración en `config.yaml`.
- [ ] Registrar en un CSV los correos enviados y fallidos.

---

## Licencia

Uso interno para la operación de **DL 2025**. Ajustar la licencia según políticas del proyecto.

---

*Generado el 2025-08-30.*
