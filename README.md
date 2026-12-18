<div align="center">

<img src="assets/logo/mrr-badge-color.svg" alt="MRR Painting Services" width="150">

# MRR Painting Services

**Site institucional de uma empresa de pintura residencial e comercial em Cape Cod, Massachusetts.**
One page em inglês americano, feita para converter visitas de busca orgânica em pedidos de orçamento.

[**mrrpainting.com**](https://mrrpainting.com) &nbsp;·&nbsp; [Cartão de visitas](https://mrrpainting.com/redirect)

<br>

![HTML5](https://img.shields.io/badge/HTML5-0B0F2E?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-232A69?style=for-the-badge&logo=css&logoColor=white)
![JavaScript](https://img.shields.io/badge/Vanilla_JS-14519D?style=for-the-badge&logo=javascript&logoColor=white)
![Hostinger](https://img.shields.io/badge/Hostinger-2F80ED?style=for-the-badge&logo=hostinger&logoColor=white)
![WCAG 2.2 AA](https://img.shields.io/badge/WCAG_2.2-AA-1F6AD1?style=for-the-badge)

<br>

<img src="docs/preview-desktop.webp" alt="Home do site no desktop" width="100%">

<table>
  <tr>
    <td align="center"><img src="docs/preview-mobile.webp" alt="Home no celular" width="300"></td>
    <td align="center"><img src="docs/preview-card.webp" alt="Cartão de visitas no celular" width="300"></td>
  </tr>
  <tr>
    <td align="center"><sub>Home no celular</sub></td>
    <td align="center"><sub>Cartão de visitas em /redirect</sub></td>
  </tr>
</table>

</div>

<br>

## Sobre o projeto

A MRR Painting Services pinta casas e comércios em Cape Cod desde 2015. O site apresenta os serviços, as fotos reais das obras, a área atendida no mapa e as dúvidas mais comuns. Tudo leva a um formulário de orçamento em três etapas.

Não há framework, build nem dependências. São arquivos estáticos prontos para subir na Hostinger.

### Destaques

| | |
|---|---|
| **Conversão** | CTA fixo no celular (Call, Text, Free Estimate), verificador de ZIP code no hero e formulário em 3 etapas |
| **SEO** | JSON-LD `HousePainter` + `FAQPage` + `BreadcrumbList`, sitemap com imagens, URLs limpas, `llms.txt` |
| **Performance** | Fontes self hosted, imagens WebP com `srcset`, zero JavaScript de terceiros, cache longo com versionamento |
| **Acessibilidade** | Skip link, foco visível, alvos de toque de 44px+, `prefers-reduced-motion`, `prefers-contrast` e contraste AA |
| **Engajamento** | Galeria com abas Interior e Exterior e ampliação das fotos, reviews do Google ao vivo, títulos que sobem palavra por palavra, fotos reveladas como uma demão, faixa de serviços em movimento (com pausa) |
| **Tipografia** | Hanken Grotesk + Instrument Serif itálico + Geist Mono, sem palavras órfãs em nenhuma quebra de linha |
| **Antispam** | Campo isca, armadilha de tempo, limite de links e limite de envio, sem captcha |

<br>

## Páginas

| URL | Arquivo | Indexada |
|---|---|:---:|
| `/` | `index.html` | ✅ |
| `/privacy-policy` | `privacy-policy.html` | ✅ |
| `/terms-of-use` | `terms-of-use.html` | ✅ |
| `/lp/` | `lp/index.html` (landing page de pintura interna para mídia paga) | ✅ (❌ no ambiente de teste) |
| `/thanks/` | `thanks/index.html` (confirmação global dos formulários da LP) | ❌ |
| `/redirect` | `redirect.html` (cartão de visitas com site, telefone, SMS, e-mail, Instagram, Facebook e vCard) | ❌ |
| qualquer outra | `404.html` | ❌ |

Nenhuma URL mostra `.html`. O `.htaccess` redireciona `/pagina.html` para `/pagina` (301) e serve o arquivo por dentro.

<br>

## Estrutura

```
.                              ← raiz do repositório = raiz do site (public_html)
├── index.html
├── privacy-policy.html
├── terms-of-use.html
├── redirect.html
├── 404.html
├── lp/                        landing page de pintura interna (index.html, lp.css, lp.js)
├── thanks/                    página de obrigado (confirmação só depois de envio real)
├── api/
│   ├── lead.php               recebe os leads da LP (validação, antispam, gravação, aviso)
│   ├── reviews.php            nota e reviews do Google (Places API, com cache no servidor)
│   ├── config.php             configurações padrão (sem segredos)
│   └── .htaccess              só lead.php e reviews.php são acessíveis
├── css/styles.css
├── js/
│   ├── main.js                menu, animações, galeria, lightbox, reviews, ZIP checker, formulário, órfãs
│   ├── antispam.js            proteção do formulário
│   ├── track.js               dataLayer, UTM/gclid/gbraid/wbraid e cliques no telefone
│   └── zips.js                ZIP codes atendidos
├── assets/
│   ├── fonts/                 woff2 self hosted
│   ├── icons/                 favicons e ícones do manifest
│   ├── img/                   fotos WebP (com .json de procedência)
│   ├── logo/
│   └── mrr-painting-services.vcf
├── .htaccess                  HTTPS, URLs limpas, cache e cabeçalhos de segurança
├── robots.txt · sitemap.xml · site.webmanifest · humans.txt · llms.txt · favicon.ico
│
├── site_config.py             domínio, versão, GTM, telefone e flags de conteúdo (bloqueado no servidor)
├── build_pages.py             gera 404, legais, /redirect e o vCard     (bloqueado no servidor)
├── build_lp.py                gera /lp/ e /thanks/                      (bloqueado no servidor)
├── tools/devserver.py         servidor local com URLs limpas           (bloqueado no servidor)
├── tools/router.php           servidor local com PHP, para testar a LP (bloqueado no servidor)
└── docs/                      imagens deste README                     (bloqueado no servidor)
```

O `.htaccess` devolve 404 para `docs/`, `tools/`, arquivos `.md`, `.py`, `.json` e qualquer arquivo ou pasta que comece com ponto. Assim o repositório pode ir inteiro para o `public_html`.

<br>

## Rodando localmente

```bash
python tools/devserver.py
```

Para testar a LP com o envio real do formulário, use o servidor do PHP:

```bash
php -S 127.0.0.1:8770 -t . tools/router.php
```

Abra <http://127.0.0.1:8766> (ou a porta 8770 no caso do PHP). Esse servidor imita o `.htaccess`: `/privacy-policy` serve `privacy-policy.html` e caminhos inexistentes devolvem o `404.html`.

## Editando as páginas internas

`404.html`, `privacy-policy.html`, `terms-of-use.html`, `redirect.html` e o vCard são **gerados**. Edite o `build_pages.py` e rode:

```bash
python build_pages.py
```

A LP e a página de obrigado também são geradas: edite o `build_lp.py` e rode `python build_lp.py`.

Dados compartilhados ficam no `site_config.py`: domínio, `PRODUCTION`, versão `V`, ID do GTM, telefone, e-mail, `FACEBOOK` e as **flags de conteúdo** da LP (`licensed_insured`, `free_estimate`, `show_localities`) e `REVIEWS`. Só ligue uma flag depois que a MRR confirmar a informação. Depois de mudar o arquivo, rode os dois scripts.

<br>

## Publicando na Hostinger

1. No hPanel, em **Avançado › Git**, conecte este repositório no branch `main` com o diretório de instalação vazio (raiz do `public_html`). Use **Deploy** a cada atualização, ou ative o deploy automático pelo webhook.
2. Ative o SSL do domínio no hPanel.
3. Troque a versão dos arquivos em todas as páginas (veja abaixo).
4. Envie o `sitemap.xml` no Google Search Console.

### Cache

| Tipo | Cache |
|---|---|
| HTML | sempre revalida, cada deploy aparece na hora |
| CSS, JS, fontes | 1 ano, `immutable` |
| Imagens | 30 dias |
| manifest, txt, xml | 1 dia |

CSS e JS são chamados com `?v=20261218.1`. **A cada deploy, troque esse número** no `index.html` e no `site_config.py` (constante `V`), depois rode os scripts, para todo mundo receber a versão nova.

<br>

## Formulários e leads

Os dois formulários (home e LP) entregam cada pedido por dois caminhos:

| Caminho | O que faz | Onde configura |
|---|---|---|
| **Web3Forms** | manda o pedido por e-mail para a empresa | chave da home no `index.html`, chave da LP em `WEB3FORMS_LP` no `site_config.py` |
| **`api/lead.php`** | valida, grava o lead e envia ao CRM (webhook) | `api/config.local.php`, só no servidor |

- **Home:** o navegador envia para os dois ao mesmo tempo. Basta um dar certo para o pedido contar como enviado.
- **LP:** o `lead.php` valida primeiro. Se o lead é novo, o navegador manda a cópia por e-mail pelo Web3Forms e abre `/thanks/`. Se o servidor estiver fora do ar, o Web3Forms leva o pedido sozinho.

> [!IMPORTANT]
> A URL do webhook tem um token secreto. Ela **nunca** entra no Git (o repositório é público), só no `api/config.local.php` do servidor. As chaves do Web3Forms são públicas por natureza. No painel do Web3Forms, restrinja cada chave ao domínio `mrrpainting.com`.

O `antispam.js` roda antes do envio:

- **Campo isca** invisível. Se um robô preencher, ele recebe um falso sucesso.
- **Tempo mínimo** de 4 segundos entre começar a preencher e enviar.
- **Limite de links:** no máximo 1 URL nos campos de texto.
- **Limite de envio:** 1 pedido por minuto por navegador.

<br>

## Landing page `/lp/` e leads

O formulário da LP tem duas etapas: **1. projeto** (serviço, prazo e ZIP) e **2. contato** (nome, telefone, e-mail e detalhes opcionais). Sem JavaScript, as duas aparecem juntas e o envio funciona igual. Ele envia para `api/lead.php`, que:

1. valida os campos no servidor (as mesmas regras da tela);
2. descarta robôs em silêncio (campo isca e envio em menos de 3 segundos);
3. limita 5 envios a cada 15 minutos por aparelho e ignora envios duplicados;
4. grava o lead **fora do `public_html`** (`../mrr-private/leads/leads-AAAA-MM.jsonl`), com UTM, gclid, gbraid e wbraid;
5. envia ao CRM pelo webhook. Se o envio falhar, o lead continua salvo e o envio é refeito depois.

Só depois de o servidor confirmar, a página envia `generate_lead` ao dataLayer (com um `lead_id` opaco, sem dados pessoais) e abre `/thanks/`. Acesso direto ao `/thanks/` mostra um conteúdo neutro. A página também envia `form_start`, `form_step` (quando a pessoa passa para a etapa 2) e `phone_click`.

### Configuração no servidor

Crie `api/config.local.php` direto no servidor, pelo Gerenciador de Arquivos do hPanel (ele fica fora do Git):

```php
<?php return [
    'webhook_url'     => 'https://…/hooks/leads/TOKEN', // CRM (IronWarden)
    'webhook_form_id' => 'form01',
    'ip_salt'         => 'uma frase longa e aleatória',
    'notify_to'       => ['mrrpaintingservices@gmail.com'],
    // 'php_email'    => true, // cópia extra por PHP mail() (pede uma caixa no domínio em from_email)
];
```

### Webhook do CRM

Cada lead novo vai por `POST` com JSON (`Content-Type: application/json`). Se o CRM falhar, o lead continua salvo e o envio é refeito depois.

```json
{
  "form_id": "form01",
  "form_placement": "home_estimate | interior_painting_hero | interior_painting_bottom",
  "lead_id": "L261217-7e9fda41f2",
  "created_at": "2026-12-17T07:22:37-05:00",
  "site": "mrrpainting.com",
  "page": "/",
  "name": "…", "phone": "(774) 555-0123", "phone_e164": "+17745550123", "email": "…",
  "zip_code": "02664", "zip_in_service_area": true,
  "service": "Interior painting, Cabinets and doors",
  "timeline": "Within 1 to 3 months",
  "contact_preference": "Text",
  "message": "…",
  "utm_source": "google", "gclid": "…"
}
```

Os campos de UTM, `gclid`, `gbraid`, `wbraid`, `landing_page` e `referrer_host` só aparecem quando existem. Com `webhook_secret` no config, o envio leva o cabeçalho `X-MRR-Signature` (HMAC SHA-256 do corpo).

### Reviews do Google na home

A seção de reviews da home busca a nota, o total e as reviews mais recentes direto do Perfil da Empresa no Google, pelo `api/reviews.php`. A chave fica só no servidor, e a resposta fica em cache por 12 horas para não gastar chamadas. Sem chave, ou se o Google falhar, a seção mostra o link para as reviews no Google, como antes.

1. No [Google Cloud Console](https://console.cloud.google.com/), crie um projeto com faturamento ativo e ative a **Places API (New)**.
2. Crie uma chave de API e restrinja: **API restrictions** só para Places API (New) e **Application restrictions** pelo IP do servidor da Hostinger.
3. Adicione ao `api/config.local.php`:

```php
    'google_places_key' => 'AIza...',
    // 'google_place_id' => 'ChIJ...', // opcional: sem ele, o ID é achado uma vez pelo nome da empresa
```

Enquanto a chave não existe, a seção mostra as reviews copiadas palavra por palavra do perfil (bloco `reviews-static` no fim do `index.html`, atualizado à mão). Com a chave, o feed ao vivo substitui esse bloco.

O Google devolve até 5 reviews ("mais relevantes"). Cards com menos de 4 estrelas não aparecem (`reviews_min_stars`), mas a nota média e o total mostram tudo, como no Google. Com cache de 12 horas são cerca de 60 chamadas por mês, dentro da cota gratuita da Places API.

### GTM

O container `GTM-MBSLQ7XJ` está em todas as páginas. As tags de GA4 e Google Ads são criadas dentro do GTM, usando o evento `generate_lead` como conversão principal.

### Domínio e ambiente de teste

O domínio oficial é **mrrpainting.com** (`SITE_URL` e `PRODUCTION = True` no `site_config.py`). Canonical, Open Graph, JSON-LD, sitemap, robots, llms e vCard usam esse endereço. O `www` redireciona para o domínio sem `www`, sempre em HTTPS.

Se o mesmo repositório for publicado no `mrrpainting.escolats.com.br`, o `.htaccess` envia `X-Robots-Tag: noindex, nofollow` lá, e o teste nunca concorre com o site oficial no Google.

<br>

## Regras de conteúdo

- Inglês americano, sem travessões e sem ponto e vírgula.
- Títulos e botões em Title Case, sem palavras órfãs.
- Nenhum depoimento, nota ou foto inventada. As fotos de obra são da MRR, sem EXIF nem localização.

<br>

<div align="center">

Design e desenvolvimento por **[Eu Sou TS](https://eusouts.com.br/)**

<sub>© 2026 MRR Painting Services. Todos os direitos reservados.</sub>

</div>
