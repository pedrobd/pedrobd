# Tricarneiro — redesign

O site [tricarneiro.com](https://tricarneiro.com/) (Miguel Carneiro, treinador de triatlo) refeito como um site estático, rápido e sem dependências.

## Como abrir

```bash
python3 -m http.server 8000
# abre http://localhost:8000
```

Também pode ser alojado tal como está em qualquer alojamento estático: Netlify, Vercel, GitHub Pages, Cloudflare Pages ou a pasta `public_html` da Hostinger.

## Estrutura

```
index.html            página única, com HTML semântico e dados estruturados (JSON-LD)
assets/css/style.css  sistema de design: tokens, componentes e layout responsivo
assets/js/main.js     interações, em JavaScript puro (~20 KB, sem jQuery)
assets/img/           imagens otimizadas em WebP (cerca de 1,7 MB no total; o original tinha PNG/JPG até 1 MB cada)
assets/fonts/         Anton, Inter e JetBrains Mono alojadas localmente (SIL OFL)
```

## O que mudou

### Design
- **Uma linguagem visual coerente.** O original usava 6 famílias tipográficas (Anton, Bebas, Cinzel, Playfair, Inter, Space Mono); agora são 3, com uma escala tipográfica consistente.
- **Paleta reduzida:** preto, osso e o laranja da marca (#F5A623). Cada modalidade tem uma cor própria (natação azul, ciclismo laranja, corrida coral), usada nos gráficos e no logótipo.
- **Novo logótipo tipográfico.** As três barras representam as três modalidades.
- **Hero com prova social imediata:** estatísticas (256h, 1º ibérico, 5+ ultras, 12+ anos), avaliação 5.0 no Google e uma palavra rotativa (Ironman / 70.3 / Sprint / Ultra).
- **"Hoje vs. com o Miguel":** o bloco de dores e soluções passa a ser um contraste visual.
- **Totalmente responsivo,** com menu mobile em ecrã inteiro e um CTA fixo no fundo do ecrã em mobile.

### Funcionalidades novas ou melhoradas
| Funcionalidade | Detalhe |
|---|---|
| **Percurso interativo** | Separadores por prova, com distância total, tempo, barra natação/bike/corrida e escala em "nº de Ironmans" (o DECA são 10). Navegável por teclado. |
| **Diagnóstico (quiz)** | 8 perguntas com ramificação por nível, barra de progresso, botão voltar e atalhos de teclado A/B/C/D. No fim **recomenda um plano**, que fica destacado na secção Planos, e mostra um formulário validado. |
| **Envio do contacto** | Abre o WhatsApp ou o email com a mensagem já escrita, incluindo as respostas ao diagnóstico. Não precisa de backend. |
| **Planos** | Alternador Mensal/Anual (−15% nos Elite, com o preço e a poupança calculados). Cada plano tem um botão de WhatsApp com a mensagem pré-escrita. Aviso de "equipa cheia / lista de espera". |
| **Calculadora de prova** *(nova)* | Super Sprint → Ironman: ritmos de natação, bike e corrida e as transições dão o tempo previsto, os parciais e a verificação do tempo limite (70.3: 8h30, Ironman: 17h). Os valores ficam guardados no browser. |
| **Testemunhos** | Carrossel com scroll-snap, setas, pontos e "ler mais" nos textos longos. |
| **Media & Imprensa** | Filtros com contagem. Os vídeos abrem num modal com `youtube-nocookie`, carregado só ao clicar. |
| **FAQ** *(nova)* | 7 perguntas, todas baseadas em informação que já estava no site. |

### Técnico
- **Desempenho:** sem jQuery e sem plugins WordPress; imagens em WebP com `loading="lazy"`; fontes com preload.
- **Privacidade/RGPD:** fontes locais (sem Google Fonts) e YouTube só após clique. Não há cookies de rastreio, por isso o banner de cookies deixa de ser necessário.
- **SEO:** title e description, Open Graph, `canonical`, JSON-LD (`Person` + `ProfessionalService` com os planos) e hierarquia de títulos correta.
- **Acessibilidade:** skip link, `:focus-visible`, ARIA nos separadores, modal e toggles, `prefers-reduced-motion` e contraste AA.

## Notas para pôr em produção
- Os PDFs de imprensa, a versão inglesa e as políticas de privacidade/cookies apontam para os URLs atuais em `tricarneiro.com`. Se o site for migrado, copiar `/img/*.pdf` e as páginas legais.
- Para receber os contactos num servidor (em vez de WhatsApp/email), basta trocar o `submit` em `assets/js/main.js` por um `fetch` para Formspree, Netlify Forms ou outro serviço semelhante.
- Bandeiras: [flag-icons](https://github.com/lipis/flag-icons) (MIT).
