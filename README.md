<div align="center">

<img src="assets/logo/mrr-badge-color.svg" alt="MRR Painting Services" width="150">

# MRR Painting Services

**Site institucional de uma empresa de pintura residencial e comercial em Cape Cod, Massachusetts.**
One page em inglês americano, feita para converter visitas de busca orgânica em pedidos de orçamento.

[**mrrpainting.escolats.com.br**](https://mrrpainting.escolats.com.br) &nbsp;·&nbsp; [Cartão de visitas](https://mrrpainting.escolats.com.br/redirect)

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

A MRR Painting Services pinta casas e comércios em Cape Cod desde 2015. O site apresenta os serviços, as fotos reais das obras, o processo de trabalho e as dúvidas mais comuns. Tudo leva a um formulário de orçamento em três etapas.

Não há framework, build nem dependências. São arquivos estáticos prontos para subir na Hostinger.

### Destaques

| | |
|---|---|
| **Conversão** | CTA fixo no celular (Call, Text, Free Estimate), verificador de ZIP code no hero e formulário em 3 etapas |
| **SEO** | JSON-LD `HousePainter` + `FAQPage` + `BreadcrumbList`, sitemap com imagens, URLs limpas, `llms.txt` |
| **Performance** | Fontes self hosted, imagens WebP com `srcset`, zero JavaScript de terceiros, cache longo com versionamento |
| **Acessibilidade** | Skip link, foco visível, alvos de toque de 44px+, `prefers-reduced-motion`, `prefers-contrast` e contraste AA |
| **Tipografia** | Hanken Grotesk + Instrument Serif itálico + Geist Mono, sem palavras órfãs em nenhuma quebra de linha |
| **Antispam** | Campo isca, armadilha de tempo, limite de links e limite de envio, sem captcha |

<br>

## Páginas

| URL | Arquivo | Indexada |
|---|---|:---:|
| `/` | `index.html` | ✅ |
| `/privacy-policy` | `privacy-policy.html` | ✅ |
| `/terms-of-use` | `terms-of-use.html` | ✅ |
| `/redirect` | `redirect.html` (cartão de visitas com site, telefone, SMS, e-mail, Instagram e vCard) | ❌ |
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
├── css/styles.css
├── js/
│   ├── main.js                menu, revelação no scroll, ZIP checker, formulário, órfãs
│   ├── antispam.js            proteção do formulário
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
├── build_pages.py             gera 404, legais, /redirect e o vCard     (bloqueado no servidor)
├── tools/devserver.py         servidor local com URLs limpas           (bloqueado no servidor)
└── docs/                      imagens deste README                     (bloqueado no servidor)
```

O `.htaccess` devolve 404 para `docs/`, `tools/`, arquivos `.md`, `.py`, `.json` e qualquer arquivo ou pasta que comece com ponto. Assim o repositório pode ir inteiro para o `public_html`.

<br>

## Rodando localmente

```bash
python tools/devserver.py
```

Abra <http://127.0.0.1:8766>. Esse servidor imita o `.htaccess`: `/privacy-policy` serve `privacy-policy.html` e caminhos inexistentes devolvem o `404.html`.

## Editando as páginas internas

`404.html`, `privacy-policy.html`, `terms-of-use.html`, `redirect.html` e o vCard são **gerados**. Edite o `build_pages.py` e rode:

```bash
python build_pages.py
```

Para mostrar o Facebook no cartão de visitas, preencha `FACEBOOK` no topo do script e gere de novo.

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

CSS e JS são chamados com `?v=20261211`. **A cada deploy, troque esse número** no `index.html` e no `build_pages.py` (constante `V`) para todo mundo receber a versão nova.

<br>

## Formulário

O envio usa o [Web3Forms](https://web3forms.com), sem backend. Os pedidos chegam no e-mail da empresa.

> [!IMPORTANT]
> Antes de publicar, substitua `YOUR_WEB3FORMS_ACCESS_KEY` no `index.html` pela chave gerada no Web3Forms. Sem ela o formulário não envia.

O `antispam.js` roda antes do envio:

- **Campo isca** invisível. Se um robô preencher, ele recebe um falso sucesso.
- **Tempo mínimo** de 4 segundos entre começar a preencher e enviar.
- **Limite de links:** no máximo 1 URL nos campos de texto.
- **Limite de envio:** 1 pedido por minuto por navegador.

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
