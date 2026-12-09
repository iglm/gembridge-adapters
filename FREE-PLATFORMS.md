# Todas las plataformas IA con cuota gratis utilizables con GemBridge/companion — 2026-12-09

Autor: Lucas Mateo Tabares Franco. Orden de Lucas 2026-12-09 09:46–09:49 Bogotá: incluir OpenCode cuota gratis, GitHub, Qwen, DeepSeek y TODAS las plataformas IA que dan cuota gratis que podríamos utilizar; ChatPRD y cosas así; Consensus, Perplexity y similares; z.ai GLM Zhipu; y la clave: **no perder el hilo, aprovechar cuotas gratis como Gemini, con sistema de rotación usando cola/bloqueos/evidence del companion para que cualquier obrero gratis retome**.

Método: fuentes abiertas leídas hoy 2026-12-09, oficiales primero. **No se conectó ninguna cuenta, no se creó ninguna clave, no se subió ningún documento.** Cifra no leída en oficial = [por verificar]. Pausa PR al dueño vigente.

## La imagen mental, despacio, con ejemplo de finca

Lucas, imagina que en la finca no hay un solo jornalero contratado de planta, sino una fila de jornaleros que regalan unas horas: Gemini regala su jornada hasta que se cansa, OpenCode trae otros que no cobran pero a veces cuentan lo que vieron, Groq es el rápido que no repite lo hablado, Consensus es el bibliotecario que busca papers pero en gratis no te da el DOI, ChatPRD es el ingeniero de producto que solo regala tres conversaciones cortas. Si cada jornalero trabaja en su cuaderno, al irse se pierde el hilo. Por eso el mayordomo —el companion con sus 20 herramientas— es el dueño del hilo: la **cola** dice qué misión va y en qué estado, la **bandeja de bloqueos** dice por qué se paró y quién desbloquea, el **paquete de evidencia** guarda huellas de lo producido, **claims_validate** revisa la planilla de cifras y **prompt_render** escribe la orden del día siguiente con nombres reales. El jornalero rota; la libreta no. Esa es toda la estrategia: **cuota gratis desechable, hilo permanente en casa**.

Tres formas de entrar, no confundir: (1) **cliente MCP**: la plataforma entra por la puerta GemBridge (HTTPS+OAuth) o habla local stdio con el companion — Gemini web probado, Claude, OpenCode, Cline, Zed; (2) **API obrero**: el modelo no entra, lo maneja un agente local nuestro (OpenCode/Hermes/JCode) que sí es cliente MCP — Groq, Cloudflare, Qwen, z.ai GLM Flash, OpenRouter free; (3) **app cerrada/manual**: se usa en su web y se exporta el resultado al workspace — ChatPRD free, Elicit, ResearchRabbit, NotebookLM, Manus. Solo la forma 1 y 2 alimentan la cola sin copiar-pegar; la 3 es contratista ocasional con insumos mínimos.

## Correcciones duras: lo que YA NO es gratis (listas viejas mienten)

- **GitHub Models: retirado el 30-jul-2026** (playground, catálogo, API, BYOK). No existe. Lo que sí queda: **Copilot Free 2.000 completaciones/mes** + créditos IA sin cifra pública; cloud agent NO en Free. https://docs.github.com/en/github-models · https://docs.github.com/en/copilot/about-github-copilot/subscription-plans-for-github-copilot
- **Gemini CLI personal gratis: terminó 18-jun-2026**; Google empujó a Antigravity CLI [por verificar su cuota]. Gemini **web** sigue siendo nuestro obrero probado y Gemini **API** free tier sigue, con entrenamiento en gratis fuera de EEE.
- **Qwen Code login gratis: terminó 15-abr-2026.** Queda Qwen API Model Studio Singapur: ~1M tokens/modelo elegible por 90 días.
- **Mistral API, Together (mín. US$15), HuggingFace Inference (sin crédito free), DeepSeek API: no son gratis.** DeepSeek chat web gratis sí, pero es modelo/chat, no cliente MCP.
- **Kimi Code y Claude Code: no gratis.** **Cerebras: solo US$5 crédito 30 días con tarjeta.**

## Canasta A — Obreros API gratis (agente local maneja, companion guarda hilo)

| Plataforma | Cuota gratis | MCP | Riesgo datos | Ejemplo finca | Fuente |
|---|---|---|---|---|---|
| Gemini API/AI Studio | Free tier Flash/Flash-Lite/Gemma, límites por proyecto [por verificar en su consola] | **Sí remoto nativo** | Alto en gratis: puede entrenar/revisión humana fuera EEE | Resumir capítulos ya públicos llamando companion | ai.google.dev/gemini-api/docs/billing |
| Groq | 30 RPM, 1.000 RPD, 200K tokens/día/modelo; Whisper 2.000 RPD, 8 h audio/día | No, API OpenAI-compat. | **Bajo: no entrena**, sin retención por defecto | Transcribir podcast/campo, clasificar artículos rápido | console.groq.com/docs/rate-limits |
| Cloudflare Workers AI | 10.000 Neurons/día, renueva 00:00 UTC | No (modelo); agente local sí | **Bajo: no entrena**, retención cero estándar | Embeddings/resúmenes diarios artículos | developers.cloudflare.com/workers-ai/platform/pricing |
| z.ai GLM (Zhipu) | Chat chat.z.ai gratis sin cuenta [límite no publicado]; API GLM-4.7-Flash, 4.5-Flash, 4.6V-Flash **US$0**; Coding Plan desde US$18/mes NO gratis | API OpenAI/Anthropic-compat.; MCP propio de búsqueda/lector en plan pago; cliente MCP vía OpenCode/Cline | Medio-alto [por verificar términos/entrenamiento y residencia China] | Obrero Flash gratis para formatear, clasificar, borradores con material público; visión 4.6V para fotos de lote de prueba | vibecoding.app/blog/zhipu-ai-glm-pricing (lectura oficial 02-dic-2026); inferencehub.org/blog/z-ai-pricing-2026 |
| Qwen Model Studio (Singapur) | ~1M tokens/modelo elegible, 90 días, interruptor free-quota-only | [por verificar]; API DashScope | Bajo-medio: declara no entrenar | Sprint 90 días: capítulo→guion/clase | alibabacloud.com/help/en/model-studio/model-pricing |
| OpenRouter free | Modelos :free 20 RPM, 50 RPD (1.000 si compró US$10 alguna vez) | Servidor MCP propio de catálogo; obrero por API | Variable por endpoint, algunos entrenan | Comodín variedad, comparar modelos curso | openrouter.ai/collections/free-models |
| NVIDIA NIM | Hasta 40 RPM prototipo, sin cobro token | No | Alto: solo evaluación, registra prompts, no producción | Evaluar modelo grande en borrador interno | build.nvidia.com |
| Cohere trial | 20 req/min, 1.000 llamadas/mes; Embed/Rerank | [por verificar] | Medio-alto: trial no comercial/producción | Prototipo buscador semántico biblioteca | docs.cohere.com/docs/rate-limits |
| SambaNova | 20 req/día/modelo | [por verificar] | Medio, retención hasta 30 días DPA | Respaldo 20 titulares/día | docs.sambanova.ai/docs/en/models/rate-limits |
| Pollinations | Anónimo 100 resp/día, 45 s entre llamadas, texto+imagen | [por verificar] | Medio, proveedores comunitarios | Portadas/ilustraciones de prueba | github.com/pollinations/pollinations APIDOCS |
| Cerebras | US$5/30 días con tarjeta, no permanente | [por verificar] | Medio-bajo, no retiene | Prueba velocidad un mes | inference-docs.cerebras.ai/support/rate-limits |

**Veredicto A:** obreros reales ya: **Groq + Cloudflare** (limpios, no entrenan), **Gemini** (MCP nativo, solo material público), **z.ai GLM Flash** (gratis de verdad, cautela datos), **Qwen** sprint 90 días. OpenRouter/NVIDIA/Cohere/SambaNova/Pollinations = comodines con letra pequeña.

## Canasta B — Agentes de código gratis/freemium (cliente MCP o no)

| Plataforma | Cuota gratis | MCP/GemBridge | Riesgo | Veredicto |
|---|---|---|---|---|
| **OpenCode** | Modelos gratis sin cuenta, cifra diaria no publicada [por verificar], rotan y son «limited time»; v2 | **Sí local+remoto** | Medio-alto: varios free pueden retener/entrenar según modelo | **Principal obrero código gratis**, solo datos no sensibles en free; BYOK/local para privado. opencode.ai |
| GitHub Copilot Free | 2.000 completaciones/mes + créditos IA sin cifra; cloud agent no | Sí en Copilot, Free [por verificar] | Medio, revisar opt-out entrenamiento | Diario ligero VS Code |
| Freebuff | Gratis con anuncios, límites horas/país [por verificar Colombia] | Sí .agents/mcp.json, remoto [por verificar] | **Alto**: anuncios, análisis prompts | Solo datos ficticios |
| Windsurf/Devin Free | Tab ilimitado, cuota agente ligera sin cifra | Sí, Free [por verificar] | Medio-alto free entrenamiento opt-out pago | Probar, detrás OpenCode |
| Cursor Free | Agente limitado sin cifra | MCP parece pago | Medio | Solo prueba editor |
| Trae | 5.000 autocomplet./mes reportado [por verificar] | MCP reportado | **Alto** ByteDance telemetría | Evitar datos reales |
| Zed / Cline / Roo / Continue | Cliente $0 BYOK/local, sin inferencia gratis | **Sí, Cline/Zed fuertes** | Variable según modelo; local bajo | **Arneses limpios** para GemBridge + modelo gratis/local. Continue reportado congelado 2026 |
| Aider | $0 BYOK/local | No nativo | Bajo-medio | Bueno sin MCP |
| Jules | 15 tareas/24 h, 3 concurrentes [por verificar oficial] | MCP lista cerrada, **no GemBridge** | Medio-alto clona repo en nube Google | Tareas GitHub, no puerta |
| Codex/ChatGPT Free | Limitado escritorio [por verificar cuenta] | MCP en superficies completas, Free [por verificar] | Medio | Explorar, no depender |
| Bolt / Lovable / v0 / Replit | Bolt 1M tokens/mes, 300K/día verificado; Lovable 5 créditos/día [por verificar]; v0 7 msg/día [por verificar]; Replit opaco | MCP reportado, Free [por verificar] | Medio-alto entrenamiento free por defecto reportado | Prototipos UI/app con datos ejemplo; apagar entrenamiento |
| Qwen Code / Kimi Code / Claude Code / Gemini CLI | Ya no gratis (ver correcciones) | Sí MCP pero pago | — | No contar en cosecha |

## Canasta C — Producto/PRD/documentos/agentes (ChatPRD y afines)

Clasificación MCP/API/app cerrada, cuota y veredicto:

- **ChatPRD**: app; MCP alojado + REST **solo Pro pago**; Free **3 chats cortos** sin tarjeta, modelo básico. Declara SOC2 y no entrenar. Ejemplo: PRD curso poda. Veredicto: manual segunda opinión; PRD maestro en Markdown casa (skill prd_casa). chatprd.ai/pricing
- **Linear**: MCP oficial todos los planes; Free 2 equipos/250 issues. Candidato Frente 8 si se separa gestión software; riesgo duplicar GitHub/tablero. linear.app/docs/mcp
- **Notion**: MCP+API; IA free solo prueba limitada. No duplicar cerebro GitHub.
- **Gamma**: API+MCP también Free, 400 créditos únicos no renuevan, 10 slides/prompt. Presentación curso puntual, exportar.
- **Napkin**: API todos los planes, **500 créditos/semana** renueva; MCP beta [por verificar]. Diagramas libro/curso, descargar figura final. napkin.ai/pricing
- **Figma Make/FigJam**: MCP+API; Starter 500 créditos IA/mes. Prototipo app finca.
- **Canva AI**: MCP todos los planes; free ~20 usos IA/mes [por verificar]. Portadas/miniaturas, descargar arte.
- **Miro AI**: MCP+API; Free 25 créditos IA/mes, 100 llamadas MCP/día según ayuda [reconfirmar]. Mapa embudo.
- **Productboard**: MCP+API; Free 50 créditos IA/mes workspace. Feedback Frente 8, aún sin volumen.
- **NotebookLM**: app cerrada, API/MCP preview [por verificar]; Free 100 notebooks/50 fuentes. Estudiar fuentes HLB, no biblioteca maestra ni inéditos.
- **Obsidian**: local Markdown $0, sin MCP oficial, plugins comunitarios. **El más compatible**: archivos en workspace/GitHub que Gemini lee por GemBridge, riesgo bajo núcleo.
- **Granola/Fireflies/Otter**: reuniones; Granola MCP todos los planes, Free historial 30 días; Fireflies API+MCP Free 500 req/día, 3 resúmenes/mes; Otter 300 min/mes. Solo reuniones comerciales autorizadas, jamás Luisa/salud/derecho.
- **Manus** 300 créditos/día tope 1.500/mes [por verificar], **Genspark** 100/día, **Skywork** 120/día: agentes nube cerrados, manual/API potencial, insumos mínimos, verificar todo.
- **Monica** 40 consultas básicas/día, **Merlin** sin API, **HARPA** 100 chats/día con sesión propia + consume MCP: capas navegador, manual; HARPA potente pero riesgo sesiones.
- **Tana** MCP local gratis Outliner; **Capacities** MCP solo Pro; **Dovetail** sin free US$4.800/año; **Tome cerrado 2025, Mem cerrando dic-2026/ene-2027: no meter conocimiento nuevo.**

## Canasta D — Investigación con fuentes (Consensus, Perplexity y similares)

Ninguna da la dosis: descubren DOI/candidatos, el companion verifica pasaje y claims_validate caza la cifra sin fuente.

| Plataforma | Tipo | Cuota gratis | Calidad/riesgo | Veredicto |
|---|---|---|---|---|
| **Consensus** | MCP+API+app | Sin cuenta 3 papers/búsqueda sin límite mensual; Free cuenta 30 llamadas/mes, 10 papers; **sin DOI/full-text en gratis** verificado docs.consensus.app/mcp-plans-and-access | Alta descubrimiento académico; consulta revela línea investigación | **Descubridor MCP sin cuenta**; DOI se resuelve OpenAlex/Crossref |
| **Perplexity** | MCP+API+app | App Free 3 Pro/día + 1 Research/mes [por verificar oficial]; MCP exige clave API paga, sin cuota gratis | Media web general, mezcla prensa/blogs | Manual barrido web; no pagar MCP teniendo gratis; nunca dosis de su síntesis |
| **Elicit** | App; API/MCP Pro+ | Basic gratis búsqueda ilimitada 138M+ papers, chat full-text; agente limitado sin cifra | Alta extracción tablas | **Mejor app manual gratis** tabla dosis húmicos, exportar DOI |
| **OpenAlex** | API+MCP oficial | Sin clave US$0,10/día ~100 búsquedas; clave gratis US$1/día ~1.000, DOI lookup gratis ilimitado, CC0 | Alta grafo citas, metadatos sucios a veces | **Pieza central** descubrimiento+DOI $0; clave solo con palabra Lucas. help.openalex.org |
| **Semantic Scholar** | API+MCP Asta | Sin clave pool compartido; clave gratis 1 req/s [por verificar hoy] | Alta grafo/TLDR/OA | Alimentadora citas paper semilla Sigatoka |
| **CORE / BASE** | API | CORE gratis sin registro límites 10 s; BASE no comercial [por verificar] | Texto completo abierto, tesis/literatura gris latina | Conseguir PDF detrás del DOI |
| **ResearchRabbit / Litmaps / Connected Papers** | App; Litmaps MCP beta escribe cuenta | RR Free Forever ilimitado 50 semillas; Litmaps free 1–2 mapas [conflicto]; CP 5 grafos/mes [por verificar] | Mapa citas, no extrae dosis | Manual mapear tema; no conectar Litmaps sin prueba |
| **Undermind / SciSpace** | MCP+app | Undermind Free sin cifra, resúmenes; SciSpace 100 créditos/mes [por verificar], citas a veces inventadas reportado | Alta potencial / media con riesgo | Probar manual acotado; re-verificar cada DOI |
| **Scite** | MCP+API | Free solo endpoints públicos sin cuota publicada; MCP desde Basic pago | Única: apoya/contradice/menciona | Pago puntual si misión lo exige |
| **You.com / Brave / Kagi / DuckDuckGo** | You MCP gratis 100/día sin clave [por verificar]; Brave API US$5 crédito/mes exige tarjeta; Kagi trial pago; Duck.ai gratis sin cifra, sin API | Web general, no académico | You mejor MCP web gratis normas/actualidad; Duck consultas sensibles sueltas |
| ChatPDF/Humata/Explainpaper/Keenious/Iris/Europe PMC | App/API | 2 doc/día, 60 págs/mes, etc. [por verificar]; Iris sin free; Europe PMC gratis biomedicina | Subir PDF = riesgo alto; agro débil Europe | Descartar frente companion en casa |

Ejemplo Sigatoka: OpenAlex/Semantic/Consensus descubren DOI → ResearchRabbit mapa → CORE PDF abierto → cifra solo si tabla paper/etiqueta ICA la sostiene → claims_validate + bloqueo si no. Ejemplo húmicos: Elicit/Undermind tabla leonardita:KOH, patrón casa 280/90 y 3 cc/L como afirmación a triangular, no verdad confirmada por plataforma.

## Sistema de rotación de cuotas sin perder el hilo (diseño casa)

**Principio:** la misión vive en el companion, no en el chat del obrero. Todo obrero, gratis o pago, entra y sale por la misma libreta.

1. **Crear misión troceada** (`workflow_mission_create` + plantilla): tandas que caben en la cuota más pequeña (ej. 1 capítulo→guion+clase+CSV; si cuota corta, sub-tanda guion solo). Definir antes: entrada exacta (ruta capítulo), salida exacta (5 archivos), verificador distinto, criterio éxito, clase de datos permitida (público / interno / jamás: Luisa, clientes, secretos, inéditos sensibles).
2. **Selector de contexto** entrega solo capítulo+manifiesto+plantilla, no biblioteca entera: ahorra cuota y datos.
3. **Checkpoint antes de tocar**; obrero trabaja; cada avance parcial se guarda en workspace con nombre de misión, nunca solo en su chat.
4. **Bloqueo codificado al agotarse cuota**: B-CUOTA (quién: Lucas/espera reset, qué sí avanza: otra misión con otro obrero, revisión), B-DOSIS, B-FUENTE, B-DATOS (clase no permitida en ese obrero). Sin bloqueo escrito, el siguiente inventa; con bloqueo, retoma.
5. **Enviar a verificación con evidence_pack** (huellas SHA-256, filas CSV, faltantes) + claims_validate + auditor cifras + guardián privacidad antes de que verificador mire. Productor jamás se completa a sí mismo.
6. **prompt_render genera la orden de relevo**: nombres reales `workflow__workflow_*`, estado, bloqueos, rutas, evidencia, qué NO repetir. El obrero entrante lee recuperación de sesión + prompt_render y sigue sin que Lucas reexplique.
7. **Tabla de rotación por clase de datos:**
   - Material público (libros publicados, capítulos sembrados): Gemini web → OpenCode free → z.ai GLM Flash → OpenRouter free → Pollinations.
   - Interno no sensible (borradores curso, código companion): Groq/Cloudflare (no entrenan) → Copilot Free → Cline/Zed+modelo local/BYOK → Qwen sprint.
   - Investigación fuentes: Consensus sin cuenta + OpenAlex/Semantic/CORE → Elicit manual → You MCP web; Perplexity manual solo barrido.
   - Producto/visual: ChatPRD free 3 chats para criticar PRD ya escrito en casa → Napkin diagramas → Canva/Gamma/Figma pieza puntual exportada.
   - Jamás gratis externo: caso Luisa, clientes Frente 8 identificables, secretos, claves, manuscritos inéditos sensibles → Muse casa / local.
8. **Calendario de resets** en la misión: diario (Groq, Cloudflare 00:00 UTC, Bolt 300K/día, Manus/Genspark/Skywork créditos día), mensual (Copilot, OpenRouter 50/día no mensual, Consensus 30/mes), 90 días (Qwen), único no renueva (Gamma 400, v0 US$5). Al caer B-CUOTA se anota fecha reset y se rota, no se espera parado.
9. **Anti-trampa:** nada de cuentas masa, VPN saltar límites, claves compartidas ni automatizar contra términos. Cuota gratis se aprovecha dentro de reglas de cada casa; si un obrero cierra gratis (GitHub Models, Gemini CLI, Qwen login), la cola ya guarda el hilo y otro retoma — esa es la prueba del diseño.
10. **Métrica:** costo por entregable verificado, % tandas retomadas sin reexplicar, bloqueos B-CUOTA resueltos por rotación vs espera, cifras cazadas por claims_validate. Si verificar cuesta más que producir, se recorta obrero, no verificación.

**Repos:** no nace repo por plataforma. Se actualiza `iglm/gembridge-adapters` con `FREE-PLATFORMS.md` (esta canasta resumida, sin dirección real ni claves) y esta investigación completa va a GitHub cerebro. Repo nuevo solo si extensión/plugin con código propio y orden de Lucas.

## Fuentes principales (leídas 2026-12-09 o lectura oficial citada con fecha)

OpenCode opencode.ai · Copilot/GitHub Models docs.github.com · Gemini ai.google.dev · Groq console.groq.com/docs/rate-limits · Cloudflare developers.cloudflare.com/workers-ai · Qwen alibabacloud.com/help/en/model-studio · OpenRouter openrouter.ai/collections/free-models · z.ai vía vibecoding.app/blog/zhipu-ai-glm-pricing e inferencehub.org/blog/z-ai-pricing-2026 · ChatPRD chatprd.ai/pricing · Linear linear.app/docs/mcp · Napkin napkin.ai/pricing · Consensus docs.consensus.app/mcp-plans-and-access · Perplexity docs.perplexity.ai · Elicit elicit.com/pricing · OpenAlex help.openalex.org · CORE core.ac.uk/services/api · Brave api-dashboard.search.brave.com/documentation/pricing. Lo marcado [por verificar] no se afirma como hecho.

## Sucesión

Sucesor: lee esta nota + adaptadores + guion audio actualizado, verifica cuota viva antes de prometer, no conecta cuentas ni crea claves sin palabra expresa de Lucas por pieza, respeta pausa PR dueño, clase de datos por obrero y regla de oro: quien produce no se aprueba, cifra sin fuente va [por verificar] o bloqueada, nada se publica sin palabra de Lucas.
