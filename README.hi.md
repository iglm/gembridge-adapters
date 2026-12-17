<p align="center"><a href="README.md">Español</a> · <a href="README.en.md">English</a> · <a href="README.zh-CN.md">中文简体</a> · <a href="README.pt.md">Português</a> · <a href="README.fr.md">Français</a> · <a href="README.de.md">Deutsch</a> · <a href="README.ja.md">日本語</a> · <a href="README.ko.md">한국어</a> · <a href="README.ru.md">Русский</a> · <a href="README.hi.md">हिन्दी</a></p>

<p align="center"><img src="assets/readme-hero.svg" alt="gembridge-adapters — Lucas Mateo Tabares Franco" width="100%"></p>

<p align="center">[![License: MIT](https://img.shields.io/badge/license-MIT-16a34a?style=flat-square)](LICENSE) [![CI](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml/badge.svg)](https://github.com/iglm/gembridge-adapters/actions/workflows/ci.yml) [![Python](https://img.shields.io/badge/Python-0f3d24?style=flat-square&logo=python&logoColor=white)](https://github.com/iglm/gembridge-adapters) [![Last commit](https://img.shields.io/github/last-commit/iglm/gembridge-adapters?style=flat-square&color=f59e0b)](https://github.com/iglm/gembridge-adapters/commits) [![Author](https://img.shields.io/badge/author-Lucas%20Mateo%20Tabares%20Franco-7c4a12?style=flat-square)](https://lucasmateo.cloud)</p>

<p align="center"><strong>हिन्दी</strong> · <a href="https://lucasmateo.cloud">lucasmateo.cloud</a> · <a href="https://github.com/iglm">Lucas Mateo Tabares Franco की प्रोफ़ाइल</a></p>

# gembridge-adapters

कोड दोहराए बिना, भिन्न MCP क्लाइंटों से gembridge-companion और एक दूरस्थ GemBridge एंडपॉइंट उपयोग करने के लिए कॉन्फ़िगरेशन एडेप्टर: क्लाइंटों के बीच जो बदलता है वह फ़ाइल, उसकी मुख्य कुंजी और फ़ील्ड नाम हैं।

**आधार, योगदान और दायरा:** आधार GemBridge (mingzi206-gh की कृति, MIT) और उसका घर का companion है; इस रिपॉज़िटरी का योगदान केवल हर MCP क्लाइंट के कॉन्फ़िगरेशन एडेप्टर हैं, असली टोकन के बिना सत्यापित। कोई एडेप्टर उत्पादन को नहीं छूता न क्रेडेंशियल रखता है: हर कोई अपना एंडपॉइंट और कुंजी रिपॉज़िटरी के बाहर रखता है।

## एक नज़र में वास्तुकला

```mermaid
flowchart LR
  A["🧑‍💻 Claude Code"] --> E["🔌 सत्यापित कॉन्फ़िगरेशन"]
  B["🖱️ Cursor / VS Code"] --> E
  C["♊ Gemini CLI"] --> E
  D["🤖 OpenCode / Hermes"] --> E
  E --> F["🧩 स्थानीय companion"]
  E --> G["🌐 दूरस्थ OAuth एंडपॉइंट"]
```

## क्या शामिल है

| मार्ग | कब |
|---|---|
| स्थानीय `stdio` | क्लाइंट उसी मशीन पर companion शुरू करता है |
| दूरस्थ HTTPS + OAuth | क्लाइंट आपके GemBridge एंडपॉइंट से जुड़ता है |
| सत्यापन | संस्करणित, परीक्षित स्निपेट, असली टोकन के बिना |

## प्रवेश के दो तरीके

1. **स्थानीय (stdio):** क्लाइंट उसी मशीन पर `gembridge-companion` शुरू करता है। पहले उसे companion रिपॉज़िटरी से स्थापित करें, फिर अपने क्लाइंट के लिए स्थानीय स्निपेट कॉपी करें।
2. **दूरस्थ (HTTPS + OAuth):** क्लाइंट आपके GemBridge एंडपॉइंट से जुड़ता है। `YOUR-GEMBRIDGE-HOST` को अपने होस्ट से बदलें। असली टोकन, पेयरिंग कोड या वह निजी एंडपॉइंट जिसे आप सार्वजनिक नहीं चाहते, कभी कमिट न करें।

## एडेप्टर

| क्लाइंट | स्थानीय stdio | दूरस्थ HTTPS | फ़ोल्डर |
|---|---|---|---|
| Claude Code | `.mcp.json` | `.mcp.json` (type http) | `adapters/claude-code/` |
| Cursor | `.cursor/mcp.json` | वही फ़ाइल, `url` | `adapters/cursor/` |
| VS Code / Copilot | `.vscode/mcp.json` (`servers`) | वही फ़ाइल, type http | `adapters/vscode/` |
| OpenCode | `opencode.json` (`mcp.servers`) | वही फ़ाइल, type remote | `adapters/opencode/` |
| Gemini CLI | `.gemini/settings.json` | वही फ़ाइल, `httpUrl` | `adapters/gemini-cli/` |
| Kimi Code | `mcp.json` [अपने संस्करण में सत्यापित करें] | वही फ़ाइल, `url` | `adapters/kimi-code/` |
| Windsurf / Devin | `mcp_config.json` | वही फ़ाइल, `serverUrl` | `adapters/windsurf/` |
| Hermes Agent | `config.yaml` स्निपेट | वही स्निपेट, url | `adapters/hermes/` |
| Claude web | — | URL द्वारा कस्टम कनेक्टर | `adapters/claude-web/` |
| Gemini web | — | URL द्वारा कस्टम कनेक्टर | `adapters/gemini-web/` |
| ChatGPT | — | कस्टम MCP ऐप [प्लान सत्यापित करें] | `adapters/chatgpt/` |

## हमेशा पहली परीक्षा

क्लाइंट कोई भी हो: पहले उपकरण सूचीबद्ध करें, फिर एक हानिरहित पठन कॉल करें (उदाहरण के लिए `workflow_mission_templates` या `workflow_mission_list`)। GemBridge हब के माध्यम से companion उपकरण उपसर्ग के साथ दिखाई देते हैं, उदा. `workflow__workflow_mission_list`। सहेजा गया कॉन्फ़िगरेशन प्रमाण नहीं है; लौटा हुआ उपकरण परिणाम है। `prompts/first-test.md` देखें।

## हर एडेप्टर के साथ यात्रा करने वाले नियम

- उत्पादक अपना काम कभी स्वीकृत नहीं करता; भिन्न सत्यापनकर्ता पूरा करता है।
- आँकड़े और खुराक केवल स्रोत के साथ, या `[por verificar]` चिह्नित।
- मालिक के शब्द के बिना कुछ प्रकाशित नहीं होता।
- वर्कस्पेस या कॉन्फ़िगरेशन में कोई रहस्य, निजी मामला या ग्राहक डेटा नहीं।

## सत्यापित करें

```bash
python3 tools/validate_adapters.py
python3 -m unittest discover -s tests
```

सत्यापनकर्ता हर JSON स्निपेट को पार्स करता है, रहस्य-जैसे मानों और असली-जैसे निजी एंडपॉइंटों को अस्वीकार करता है, और जाँचता है कि दस्तावेज़ित उपकरण सूची में इन एडेप्टरों द्वारा कवर किए गए companion उपकरण हों। शून्य निर्भरताएँ।

स्पेनिश मार्गदर्शिका: [README.md](README.md)। MIT लाइसेंस।

## यहाँ से शुरू करें

1. पहले companion का README पढ़ें: https://github.com/iglm/gembridge-companion
2. `adapters/` के नीचे अपना क्लाइंट चुनें, उसका कॉन्फ़िगरेशन कॉपी करें और केवल एंडपॉइंट प्लेसहोल्डर को अपने GemBridge URL से बदलें।
3. क्लाइंट से उपकरण सूचीबद्ध करें, फिर किसी भी मिशन से पहले एक हानिरहित पठन कॉल करें।

केवल कॉन्फ़िगरेशन: इस रिपॉज़िटरी में रहस्य, टोकन या निजी एंडपॉइंट नहीं हैं। असली पेयरिंग कोड या क्रेडेंशियल यहाँ कभी कमिट न करें।

## रखरखाव स्थिति (2026-12-10)

- ग्यारह क्लाइंट एडेप्टर दस्तावेज़ित हैं; क्लाइंट इंटरफ़ेस और प्लान सीमाएँ अक्सर बदलती हैं, इसलिए हर एडेप्टर अपने संस्करण में सत्यापित करने का नोट रखता है।
- हर संपादन के बाद सत्यापित करें: `python3 tools/validate_adapters.py` और `python3 -m unittest discover -s tests`।
- companion उपकरण गिनती companion README में रहती है, पुराने आँकड़ों से बचने के लिए यहाँ दोहराई नहीं गई।

## 🔀 कार्यप्रवाह

ये तीन आरेख दिखाते हैं कि MCP क्लाइंट कैसे जुड़ते हैं, एडेप्टर चरण-दर-चरण कैसे स्थापित होता है और कॉन्फ़िगरेशन सचमुच काम करता है यह कैसे सत्यापित होता है, रिपॉज़िटरी में रहस्यों के बिना।

### 1. वास्तुकला

क्लाइंटों के बीच जो बदलता है वह कॉन्फ़िगरेशन फ़ाइल, उसकी मुख्य कुंजी और फ़ील्ड नाम हैं; गंतव्य वही है: `stdio` द्वारा स्थानीय companion या OAuth के साथ HTTPS द्वारा दूरस्थ GemBridge एंडपॉइंट।

```mermaid
flowchart LR
  A["🧑‍💻 Claude Code"] --> E["🔌 adapters में क्लाइंट-वार एडेप्टर"]
  B["🖱️ Cursor और VS Code"] --> E
  C["♊ Gemini CLI"] --> E
  D["🤖 OpenCode, Hermes और वेब क्लाइंट"] --> E
  E --> F["💻 स्थानीय stdio मार्ग: उसी मशीन पर companion"]
  E --> G["🌐 OAuth और आपके अपने होस्ट के साथ दूरस्थ HTTPS मार्ग"]
  F --> H["🧩 companion उपकरण"]
  G --> H
  H --> I["📋 सत्यापन और सबूत के साथ मिशन"]
```

### 2. कार्यप्रवाह और चरण-दर-चरण उपयोग

```mermaid
flowchart TD
  A["1. पहले companion README पढ़ें"] --> B["2. adapters फ़ोल्डर में अपना क्लाइंट चुनें"]
  B --> C{"स्थानीय या दूरस्थ मार्ग?"}
  C -->|स्थानीय| D["3. companion स्थापित करें और stdio स्निपेट कॉपी करें"]
  C -->|दूरस्थ| E["3. स्निपेट कॉपी करें और केवल होस्ट प्लेसहोल्डर बदलें"]
  D --> F["4. क्लाइंट से उपकरण सूचीबद्ध करें"]
  E --> F
  F --> G["5. एक हानिरहित पठन कॉल करें"]
  G --> H{"क्या असली परिणाम लौटा?"}
  H -->|नहीं| X["↩️ फ़ाइल, मुख्य कुंजी और क्लाइंट संस्करण जाँचें"]
  X --> B
  H -->|हाँ| I["✅ मिशन काम करना शुरू करें"]
```

### 3. सत्यापन और गुणवत्ता

सहेजा गया कॉन्फ़िगरेशन प्रमाण नहीं है: सबूत हरा सत्यापनकर्ता, पास होते परीक्षण और क्लाइंट से पहली असली कॉल है।

```mermaid
flowchart TD
  A["📥 नया या संपादित एडेप्टर"] --> B["🧪 tools/validate_adapters.py चलाएँ"]
  B --> C{"वैध JSON, रहस्य या निजी एंडपॉइंट नहीं?"}
  C -->|नहीं| X["⛔ स्निपेट ठीक करें, असली टोकन कभी न चिपकाएँ"]
  X --> B
  C -->|हाँ| D["🧪 unittest से परीक्षण चलाएँ"]
  D --> E{"क्या companion उपकरण कवरेज बना रहता है?"}
  E -->|नहीं| X
  E -->|हाँ| F["🔎 अपने क्लाइंट संस्करण में पहली परीक्षा"]
  F --> G{"क्या यह उपकरण सूचीबद्ध करता और पठन का उत्तर देता है?"}
  G -->|नहीं| Y["↩️ समायोजित करें और अपने संस्करण में सत्यापित करने का नोट छोड़ें"]
  Y --> B
  G -->|हाँ| H["✅ सबूत के साथ सत्यापित एडेप्टर"]
```

---

*समापन (संशोधन 2026-12-13): सक्रिय और घर द्वारा अनुरक्षित। उपयोग: यहाँ से शुरू करें और सत्यापित करें का पालन करें; हर एडेप्टर MCP क्लाइंट से जोड़ने से पहले परखा जाता है। इस README में कोई कुंजी, टोकन या निजी डेटा नहीं; रहस्य रिपॉज़िटरी के बाहर, सुरक्षित तिजोरी में रहते हैं। लेखक: Lucas Mateo Tabares Franco।*

## स्पेनिश मार्गदर्शिका (खेत रूपक)

लेखक: Lucas Mateo Tabares Franco।

खेत की कल्पना करें: अध्याय गोदाम वही है, GemBridge फ़ोर्क अस्थायी कुंजी वाला दरवाज़ा है और companion नोटबुक और companion के वर्तमान उपकरणों के साथ प्रबंधक है (उसका README देखें)। प्लेटफ़ॉर्म बदलना —Gemini, Claude, Cursor, VS Code, OpenCode, Kimi, Raquel— मज़दूर या आगंतुक कृषि-वैज्ञानिक बदलना है, गोदाम या प्रबंधक बदलना नहीं।

इसीलिए प्रति प्लेटफ़ॉर्म रिपॉज़िटरी नहीं बनाई गई: MCP पहले से साझा प्लग है और लगभग किसी प्लेटफ़ॉर्म को एडेप्टर कोड नहीं चाहिए, केवल भिन्न कॉन्फ़िगरेशन पर्ची चाहिए। यह रिपॉज़िटरी वे पर्चियाँ रखती है, प्रति क्लाइंट एक, सत्यापित और रहस्यों के बिना, ताकि companion का मूल स्वच्छ और निर्भरता-रहित रहे। निर्णय का विवरण `DECISION.md` में है।

प्रवेश के दो तरीके: स्थानीय में क्लाइंट उसी मशीन पर `gembridge-companion` शुरू करता है; दूरस्थ में क्लाइंट OAuth के साथ HTTPS दरवाज़े से आपके अपने GemBridge में प्रवेश करता है, `YOUR-GEMBRIDGE-HOST` को आपके पते से बदलकर। कुंजी, पेयरिंग कोड या वह निजी पता जिसे आप सार्वजनिक नहीं चाहते, कभी कमिट न करें।

हमेशा पहली परीक्षा: उपकरण सूचीबद्ध करना और एक हानिरहित पठन कॉल। कॉन्फ़िगरेशन फ़ाइल का होना कुछ सिद्ध नहीं करता; प्रमाण है कि उपकरण उत्तर दे। सभी प्लेटफ़ॉर्मों पर घर के नियम: उत्पादक स्वयं को स्वीकृत नहीं करता, आँकड़े केवल स्रोत के साथ या सत्यापित करने हेतु चिह्नित, मालिक के शब्द के बिना कुछ प्रकाशित नहीं होता और गोदाम में कोई रहस्य या निजी मामला नहीं। MIT लाइसेंस।

<!-- donaciones-lucas-mateo -->
## इस परियोजना का समर्थन करें

यह परियोजना अपने लाइसेंस के तहत मुफ़्त और ओपन सोर्स है, और ऐसी ही रहेगी। यदि यह आपको उपयोगी लगे और आप Lucas Mateo Tabares Franco के काम का समर्थन करना चाहें, तो स्वैच्छिक दान कर सकते हैं। दान इसका उपयोग करने की शर्त नहीं है, सुविधाएँ या समर्थन नहीं ख़रीदता और लाइसेंस नहीं बदलता।

- **Binance Pay ID (Binance UID):** `73300140`

<details>
<summary>क्रिप्टोकरेंसी दान</summary>

- **USDT (BEP20 / BNB Smart Chain नेटवर्क):** `0x21a82b85832c9bd69f09481ade36322aff25d125`
- **BTC (Bitcoin नेटवर्क):** `16QGQmpUQBnkSLtwcQQk8oYvLP9Er6EJQT`
- **TRX (Tron / TRC20 नेटवर्क; न्यूनतम जमा >0.99 TRX):** `TT3zts896npdPcZgv8wTtJRQV7TJzSxaxv`

हर परिसंपत्ति के लिए दिखाया गया नेटवर्क ही उपयोग करें; दूसरे नेटवर्क पर भेजने से धन की हानि हो सकती है।
</details>
