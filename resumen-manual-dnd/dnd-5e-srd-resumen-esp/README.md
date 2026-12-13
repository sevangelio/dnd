# SRD 5.2.1 de D&D 5e en Markdown (2024) — Traducción al español

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![D&D 5e 2024](https://img.shields.io/badge/D%26D%205e-2024%20(5.2.1)-red.svg)](https://www.dndbeyond.com/)
[![Format](https://img.shields.io/badge/format-markdown-blue.svg)](https://commonmark.org/)

Traducción al español del **Documento de Referencia del Sistema (SRD) 5.2.1 de D&D 5e (2024)** completo, convertido a formato Markdown limpio y apto para desarrolladores. Perfecto para desarrolladores, creadores de contenido y DMs que necesitan acceso programático a las reglas oficiales de **Dungeons & Dragons 5ª Edición** en español. Incluye las 12 clases, más de 500 conjuros, más de 400 monstruos y las reglas completas de juego de D&D 5e.

## ¿Qué es esto?

El **SRD 5.2.1 de D&D 5e (2024)** es la referencia oficial de reglas publicada por Wizards of the Coast bajo la Licencia Creative Commons Atribución 4.0 Internacional. Este repositorio proporciona el **SRD completo de Dungeons & Dragons 5ª Edición en formato Markdown** traducido al español, en lugar de PDF, lo que lo hace ideal para aplicaciones de D&D 5e, creadores de personajes, bases de datos de conjuros y mesas de juego virtuales:

- **Lectura por máquinas** — Fácil de analizar e integrar en aplicaciones
- **Control de versiones** — Rastrea cambios con Git
- **Apto para desarrolladores** — Úsalo en generadores de sitios estáticos, herramientas de documentación o APIs
- **Búsqueda eficiente** — Encuentra lo que necesitas con grep, la búsqueda de GitHub o tu IDE
- **Accesible** — Funciona con lectores de pantalla y herramientas de texto a voz

## Contenido

El SRD está organizado en archivos markdown enfocados para una navegación sencilla:

| Archivo                                        | Tamaño | Descripción                              |
| ---------------------------------------------- | ------ | ---------------------------------------- |
| [character-creation.md](character-creation.md) | 51KB   | Pasos de creación de personaje           |
| [character-origins.md](character-origins.md)   | 17KB   | Trasfondos y especies                    |
| [classes.md](classes.md)                       | 292KB  | Las 12 clases con subclases              |
| [equipment.md](equipment.md)                   | 71KB   | Armas, armaduras, equipo y herramientas  |
| [feats.md](feats.md)                           | 7,5KB  | Dotes de personaje                       |
| [spells.md](spells.md)                         | 319KB  | Lista completa de conjuros (A-Z)         |
| [magic-items.md](magic-items.md)               | 239KB  | Objetos mágicos y artefactos             |
| [playing-the-game.md](playing-the-game.md)     | 64KB   | Reglas básicas y mecánicas de juego      |
| [gameplay-toolbox.md](gameplay-toolbox.md)      | 50KB   | Reglas avanzadas y sistemas opcionales   |
| [monsters.md](monsters.md)                     | 19KB   | Resumen de estadísticas de monstruos     |
| [monsters-A-Z.md](monsters-A-Z.md)             | 506KB  | Bestiario completo                       |
| [animals.md](animals.md)                       | 137KB  | Estadísticas de animales y compañeros    |
| [rules-glossary.md](rules-glossary.md)         | 72KB   | Estados, acciones y terminología         |

**Total:** ~1,9 MB de contenido puro de reglas de D&D 5e

## Inicio rápido

### Para desarrolladores

```bash
# Clonar el repositorio
git clone https://github.com/downfallx/dnd-5e-srd-markdown.git

# Usar en tu proyecto
cp -r dnd-5e-srd-markdown ./src/data/srd
```

### Para generadores de sitios estáticos

```javascript
// Ejemplo: Cargar datos de conjuros en una app Next.js
import fs from 'fs';
import path from 'path';

const spellsPath = path.join(process.cwd(), 'data/srd/spells.md');
const spellsMarkdown = fs.readFileSync(spellsPath, 'utf8');
```

### Para desarrollo de mesas virtuales (VTT)

Integra las reglas oficiales de D&D directamente en tu mesa de juego virtual:

```typescript
// Analizar clases para la creación de personajes
import { marked } from 'marked';
import classData from './srd/classes.md';

const parsedClasses = marked.parse(classData);
```

### Para usuarios de Obsidian/Notion

Simplemente copia los archivos markdown a tu bóveda/espacio de trabajo para obtener una biblioteca de referencia de D&D completa con búsqueda de texto y enlaces.

## Casos de uso

Este repositorio es ideal para:

- 🎮 **Desarrollo de juegos** — Crea videojuegos o mesas virtuales basados en D&D
- 🤖 **Entrenamiento de IA** — Alimenta LLMs con reglas de D&D para bots de DM
- 📱 **Aplicaciones móviles** — Creadores de personajes y apps de referencia de conjuros
- 📚 **Sitios de documentación** — Crea wikis de D&D con búsqueda
- 🔧 **Desarrollo de APIs** — Datos de backend para servicios web de D&D
- 📖 **Referencia personal** — Referencia de reglas sin conexión

## Características

### Formato Markdown limpio

- Jerarquía de encabezados adecuada (`#`, `##`, `###`)
- Tablas markdown para bloques de estadísticas y datos
- Formato consistente en todos los archivos
- Sin dependencia de formatos propietarios

### Datos estructurados

Cada archivo sigue una estructura consistente:

- Encabezados de sección claros
- Subsecciones anidadas para navegación sencilla
- Tablas para estadísticas de juego
- Listas para características y habilidades

### Búsqueda eficiente

```bash
# Encontrar todos los conjuros con "fuego" en el nombre
grep -i "fuego" spells.md

# Encontrar todas las criaturas con VD 10+
grep "**Desafío:**" monsters-A-Z.md | grep -E "1[0-9]|2[0-9]"

# Listar todos los conjuros del Mago
grep -A 5 "## Conjuros del Mago" classes.md
```

## Diferencias con el PDF

### Ventajas

- **Sin necesidad de análisis** — Ya está en formato de texto estructurado
- **Compatible con Git** — Ve exactamente qué cambió entre versiones
- **Portable** — Funciona en cualquier dispositivo, sin necesidad de lector PDF
- **Personalizable** — Fácil de modificar o ampliar para contenido homebrew
- **Enlazable** — Enlaza directamente a secciones específicas en GitHub

### Notas de conversión

- Las tablas están formateadas usando markdown de GitHub (GFM)
- Los bloques de estadísticas usan formato markdown consistente
- Todo el contenido del SRD 5.2.1 oficial está preservado
- Sin formato propietario ni fuentes incrustadas

## Licencia

Este trabajo incluye material tomado del Documento de Referencia del Sistema 5.2.1 («SRD 5.2.1») de Wizards of the Coast LLC y está licenciado bajo la [Licencia Creative Commons Atribución 4.0 Internacional](https://creativecommons.org/licenses/by/4.0/).

**Eres libre de:**

- Compartir — copiar y redistribuir el material
- Adaptar — remezclar, transformar y construir sobre el material para cualquier propósito

**Bajo los siguientes términos:**

- Atribución — Debes dar crédito apropiado a Wizards of the Coast

El SRD 5.2.1 oficial se puede encontrar en el [sitio web de Wizards of the Coast](https://www.dndbeyond.com/).

## Atribución

Dungeons & Dragons, D&D, y sus respectivos logotipos son marcas registradas de Wizards of the Coast LLC.

Este repositorio contiene material del Documento de Referencia del Sistema 5.2.1, que es © 2024 Wizards of the Coast LLC. Usado bajo la Licencia Creative Commons Atribución 4.0 Internacional.

## Contribuir

¿Encontraste un problema de formato o error de conversión? ¡Las contribuciones son bienvenidas!

### Cómo contribuir

1. Haz un fork de este repositorio
2. Crea una rama de funcionalidad (`git checkout -b fix/formato-conjuros`)
3. Realiza tus cambios
4. Asegúrate de que el markdown está correctamente formateado (usa un linter como `markdownlint`)
5. Envía un pull request

### Directrices

- Preserva todo el contenido oficial exactamente como está escrito
- Mantén un formato markdown consistente
- Usa tablas para bloques de estadísticas y datos
- Añade enlaces entre secciones relacionadas donde sea útil
- Sigue la jerarquía de encabezados existente

## Preguntas frecuentes

### ¿Es esto oficial?

El contenido es oficial (SRD 5.2.1 de Wizards of the Coast), pero la conversión a markdown y la traducción al español son mantenidas por la comunidad.

### ¿Puedo usar esto en mi proyecto comercial?

¡Sí! La licencia Creative Commons Atribución 4.0 permite uso comercial. Solo proporciona atribución a Wizards of the Coast.

### ¿En qué se diferencia de otros repositorios del SRD?

- **Última versión**: Usa el SRD 5.2.1 (revisión 2024)
- **Formato limpio**: Convertido cuidadosamente con estructura consistente
- **Completo**: Todo el contenido del SRD incluido, organizado por tema
- **Mantenido**: Acepta activamente mejoras y correcciones

### ¿Qué no está incluido?

El SRD es un subconjunto de las reglas básicas de D&D. No incluye:

- Opciones de creación de personaje más allá de las del SRD
- Subclases no incluidas en el SRD
- Contenido específico de escenarios (Reinos Olvidados, Eberron, etc.)
- Contenido de aventuras y campañas

Para las reglas completas, adquiere el Manual del Jugador, la Guía del Dungeon Master y el Manual de Monstruos oficiales.

## Proyectos relacionados

¿Buscas más recursos de desarrollo para D&D?

- [5e-database](https://github.com/bagelbits/5e-database) — API de D&D 5e
- [5e-srd-api](https://github.com/5e-bits/5e-srd-api) — API REST para D&D 5e
- [open5e](https://github.com/open5e/open5e-api) — API de código abierto de D&D 5e

## Soporte

- 🐛 **¿Encontraste un error?** [Abre un issue](https://github.com/downfallx/dnd-5e-srd-markdown/issues)
- 💡 **¿Tienes una sugerencia?** [Inicia una discusión](https://github.com/downfallx/dnd-5e-srd-markdown/discussions)
- ⭐ **¿Te gusta este proyecto?** ¡Dale una estrella al repo!

## Registro de cambios

### 1.0.0 (2024)

- Lanzamiento inicial con el contenido completo del SRD 5.2.1
- Todos los archivos convertidos a formato markdown
- Organizado por tema para navegación sencilla

---

**Aviso legal:** Esta es una conversión y traducción independiente del SRD oficial de D&D 5.2.1. No está afiliada, respaldada ni patrocinada por Wizards of the Coast.
