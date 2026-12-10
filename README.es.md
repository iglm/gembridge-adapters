# gembridge-adapters — guía en español

Autor: Lucas Mateo Tabares Franco.

Imagina la finca: la bodega de capítulos es la misma, el fork GemBridge es
la puerta con llave temporal y el companion es el mayordomo con libreta y
las herramientas vigentes del companion (ver su README). Cambiar de plataforma —Gemini, Claude, Cursor, VS Code,
OpenCode, Kimi, Raquel— es cambiar de trabajador o de agrónomo visitante, no
cambiar de bodega ni de mayordomo.

Por eso no se hizo un repositorio por plataforma: MCP ya es el enchufe común
y casi ninguna plataforma necesita código adaptador, solo un papelito de
configuración distinto. Este repositorio guarda esos papelitos, uno por
cliente, validados y sin secretos, para que el núcleo del companion siga
limpio y sin dependencias. El detalle de la decisión está en `DECISION.md`.

Dos formas de entrar: en local, el cliente arranca `gembridge-companion` en
la misma máquina; en remoto, el cliente entra por la puerta HTTPS con OAuth
a tu propio GemBridge, reemplazando `YOUR-GEMBRIDGE-HOST` por tu dirección.
Nunca subas a git una clave, un código de emparejamiento ni una dirección
personal que no quieras pública.

Primera prueba siempre: listar herramientas y una llamada inocua de lectura.
Que el archivo de configuración exista no prueba nada; la prueba es que la
herramienta responda. Reglas de la casa en todas las plataformas: quien
produce no se aprueba, cifras solo con fuente o marcadas por verificar, nada
se publica sin palabra del dueño y ningún secreto ni caso personal en la
bodega. Licencia MIT.
