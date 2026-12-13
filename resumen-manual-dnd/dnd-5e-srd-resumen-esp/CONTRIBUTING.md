# Contribuir al SRD 5.2.1 de D&D en Markdown

¡Gracias por tu interés en mejorar este recurso! Este repositorio sirve a la comunidad de desarrolladores de D&D proporcionando el SRD en un formato limpio y accesible.

## Cómo contribuir

### Tipos de contribuciones bienvenidas

1. **Informes de errores** — ¿Has encontrado un error de formato o una errata? ¡Avísanos!
2. **Mejoras de formato** — Mejores estructuras de tablas, encabezados más claros, mejor legibilidad
3. **Enlaces internos** — Añade enlaces útiles entre secciones relacionadas
4. **Documentación** — Guías de integración, tutoriales
5. **Scripts y herramientas** — Analizadores, validadores, conversores o herramientas de búsqueda

### Tipos de cambios NO aceptados

- Cambios en el contenido oficial del SRD (debemos coincidir exactamente con el SRD oficial de WotC)
- Contenido homebrew (esto es solo para el SRD oficial)
- Adiciones fuera del alcance del SRD
- Reorganización estructural significativa (mantener los archivos tal cual para consistencia)

## Proceso de contribución

### 1. Antes de empezar

- Revisa los issues existentes para evitar duplicados
- Para cambios importantes, abre primero un issue para discutirlo
- Lee esta guía completamente

### 2. Realizar cambios

```bash
# Haz un fork del repositorio en GitHub

# Clona tu fork
git clone https://github.com/TU_USUARIO/dnd-5.2-srd-markdown.git
cd dnd-5.2-srd-markdown

# Crea una rama de funcionalidad
git checkout -b fix/formato-tabla-conjuros

# Realiza tus cambios
# ... edita archivos ...

# Prueba tus cambios (consulta la sección de Pruebas más abajo)

# Haz commit con un mensaje claro
git commit -m "Fix spell table formatting in spells.md"

# Sube a tu fork
git push origin fix/formato-tabla-conjuros

# Abre un pull request en GitHub
```

### 3. Directrices para Pull Requests

**Formato del título:**
- `Fix: [Breve descripción]` — Para corrección de errores
- `Improve: [Breve descripción]` — Para mejoras
- `Add: [Breve descripción]` — Para nuevas funcionalidades
- `Docs: [Breve descripción]` — Para documentación

**La descripción debe incluir:**
- Qué cambió y por qué
- Qué archivo(s) se vieron afectados
- Capturas de pantalla (si cambió el formato/diseño)
- Número de issue relacionado (si aplica)

**Ejemplo:**
```markdown
## Resumen
Corregir tabla malformada en spells.md que causa problemas de renderizado

## Cambios
- Corregida la alineación de la columna de nivel de conjuro en la tabla del Mago
- Corregidos caracteres de barra vertical faltantes en las filas 234-245

## Pruebas
- [x] Previsualizado en el renderizador markdown de GitHub
- [x] Validado con markdownlint
- [x] Verificado que la tabla se renderiza correctamente en VS Code

Fixes #42
```

## Probar tus cambios

### 1. Validación de Markdown

Instala y ejecuta markdownlint:

```bash
npm install -g markdownlint-cli

# Validar un archivo específico
markdownlint spells.md

# Validar todos los archivos
markdownlint *.md
```

### 2. Previsualización del renderizado

- Previsualiza en tu IDE (vista previa de markdown en VS Code)
- Comprueba en GitHub visualizando tu rama
- Prueba con tu caso de uso previsto (analizador, sitio estático, etc.)

### 3. Comprobar enlaces rotos

Si añadiste enlaces internos, verifica que funcionan:

```bash
# Instalar markdown-link-check
npm install -g markdown-link-check

# Comprobar enlaces
markdown-link-check README.md
```

## Directrices de contenido

### Preservar el contenido oficial

El contenido del SRD debe permanecer sin cambios respecto a la versión oficial de WotC.

**SÍ:**
- Corregir errores de formato markdown
- Mejorar la estructura de tablas para un mejor análisis
- Añadir sintaxis markdown faltante
- Corregir erratas en el formato markdown (como niveles de encabezado incorrectos)

**NO:**
- Cambiar nombres oficiales de conjuros/monstruos
- Modificar estadísticas o mecánicas de juego
- Añadir contenido homebrew
- Alterar el texto oficial de reglas
- Eliminar contenido oficial

### Estándares de formato

**Encabezados:**
```markdown
# Título principal (H1) — Uno por archivo
## Encabezado de sección (H2)
### Encabezado de subsección (H3)
#### Encabezado de detalle (H4)
```

**Tablas:**
```markdown
| Columna 1 | Columna 2 | Columna 3 |
|-----------|-----------|-----------|
| Dato      | Dato      | Dato      |
```

- Usa alineación de columnas consistente
- Incluye fila de separación de encabezado
- Alinea las barras verticales para mejorar la legibilidad (opcional pero preferible)

**Listas:**
```markdown
- Elemento de lista desordenada
  - Elemento anidado (2 espacios de sangría)

1. Elemento de lista ordenada
2. Segundo elemento
```

**Énfasis:**
```markdown
*Cursiva* o _cursiva_
**Negrita** o __negrita__
***Negrita y cursiva***
```

**Código:**
````markdown
`Código` en línea usa comillas invertidas

```
Los bloques de código usan triple comilla invertida
```
````

**Enlaces:**
```markdown
[Texto del enlace](https://example.com)
[Enlace interno](#encabezado-de-seccion)
```

### Referencias cruzadas

Al añadir enlaces internos:

```markdown
Consulta la sección de [Conjuros](#conjuros) para más información.

Para bloques de estadísticas, consulta [monsters-A-Z.md](monsters-A-Z.md#goblin).
```

- Usa enlaces relativos para archivos en el mismo directorio
- Usa enlaces de ancla para secciones dentro de un archivo
- Prueba todos los enlaces antes de enviar

## Directrices para mensajes de commit

Usa mensajes de commit claros y descriptivos:

**Bien:**
```
Fix table alignment in equipment.md
Add internal links between class features and spells
Improve monster stat block formatting
Update README with documentation improvements
```

**Mal:**
```
fix stuff
updates
changes
asdf
```

**Formato:**
```
<tipo>: <descripción corta>

<descripción larga opcional>

<pie de página opcional>
```

**Tipos:**
- `fix` — Corrección de errores
- `improve` — Mejoras al contenido existente
- `add` — Nuevas funcionalidades o contenido
- `docs` — Cambios de documentación
- `style` — Cambios de formato (sin cambio de contenido)
- `refactor` — Reestructuración sin cambiar el contenido
- `test` — Añadir o actualizar pruebas
- `chore` — Tareas de mantenimiento

## Código de conducta

### Nuestros estándares

- Sé respetuoso e inclusivo
- Da la bienvenida a los recién llegados
- Céntrate en la retroalimentación constructiva
- Respeta los puntos de vista diferentes
- Acepta las críticas constructivas con gracia

### Comportamiento inaceptable

- Acoso o discriminación
- Trolleo o comentarios insultantes
- Publicar información privada de otros
- Otra conducta no profesional

## ¿Preguntas?

- Abre un issue con la etiqueta «question»
- Inicia una discusión en GitHub Discussions
- Revisa primero los issues y discusiones existentes

## Reconocimiento

Los colaboradores serán:
- Listados en CHANGELOG.md para contribuciones significativas
- Mencionados en las notas de versión
- Acreditados en la documentación del proyecto

¡Gracias por ayudar a hacer D&D más accesible para los desarrolladores! 🎲

## Licencia

Al contribuir, aceptas que tus contribuciones se licenciarán bajo la misma Licencia Creative Commons Atribución 4.0 Internacional que cubre el proyecto.
