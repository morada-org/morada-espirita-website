# Template `evangelho-relogio`

Aviso do Evangelho online de um dia da semana. A hora em letra enorme, um relógio de linhas brancas ao
fundo (cortado no canto, com os ponteiros marcando a hora do dia) e um véu de cor sobre a foto de rosas:
forte no alto, em degradê até sumir na base, onde a foto aparece com as cores originais. Uma cor por dia.

## Preview

![](previews/evangelho-relogio/slide-01.png)

## Quando usar

Avisos fixos do Evangelho online: dia, hora e `evangelho.morada.org.br`, um post por dia. Nível 2 · Expressivo.

**Não use quando** o aviso tiver mais de um horário no mesmo post (faça um post por horário) ou for de
outro evento.

## Estrutura de slides

Post único, 1080×1350.

## Capa

```css
.slide { background: <cor> url('../../assets/images/campo-de-rosas-luz.jpg') 50% 50% / cover; }
.veu { background: linear-gradient(180deg, rgba(C,.86) 0%, rgba(C,.84) 58%, rgba(C,.62) 70%, rgba(C,.26) 82%, rgba(C,0) 93%); }
.relogio { /* SVG 1080×1350, centro (830,400), raio 470, traço branco .95, sombra suave da cor escura */ }
.assinatura { left: 96px; top: 50px; font: 38px/1.55 'Halimun'; color: <escuro>; }
.topo { left: 96px; top: 210px; }   /* frase 46px Aleo 500, fio 64×3, dia 600 Aleo 118px (172px em "Sábado") */
.hora { left: 70px; top: 584px; font: 700 560px/.85 'Aleo'; letter-spacing: -.06em; }   /* "h" a 50% */
.acesso { left: 96px; top: 1030px; height: 104px; border-radius: 52px; background: <escuro>; color: #fff; font: 500 38px 'Aleo'; }
```

Ponteiros: hora = `(h % 12) × 30°` a partir do 12, 300px; minutos no 12, 410px.

## Imagens

Fundo compartilhado `assets/images/campo-de-rosas-luz.jpg` (ver `ASSETS.md`). Sem foto por post.

## Variações permitidas (uma cor por dia)

| Dia | Véu | Texto escuro | Hora e fio |
|---|---|---|---|
| Quarta | `#cfe8fb` | `#002e5a` | `#0b4d8f` |
| Quinta | `#fbdcec` | `#6e0d3f` | `#a01560` |
| Sábado | `#fbeab8` | `#4f3806` | `#8a6212` |

Outro dia ou outro horário: nova cor clara com texto escuro de contraste mínimo 4,5:1.

## Travas

- **Fundo claro, letras escuras.** Nada de texto branco sobre a foto.
- **A base sem véu:** o degradê some antes do botão e das rosas maiores; só o botão (escuro, texto branco) fica sobre a foto.
- **Assinatura no alto**, sobre o véu, nunca sobre as rosas.
- **Véu rosa sobre as rosas azuis dá malva:** conferir; se pesar, usar véu menos saturado.

## Posts de referência

- `post-104`, `post-105` e `post-106`.
