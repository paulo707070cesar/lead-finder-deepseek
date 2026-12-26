# lead-finder-deepseek

Skill em pt-BR para o harness do **DeepSeek** encontrar, em publicações
públicas do TikTok, YouTube, Instagram e Facebook, pessoas que disseram
precisar do que um negócio vende — com as palavras exatas delas, link do
post e uma mensagem pronta para o usuário revisar e enviar ele mesmo.

**Somente leitura: nunca envia, comenta, curte, segue ou manda DM.**

Adaptação da skill [lead-finder](https://github.com/maverickmaltin/lead-finder),
de Maverick Maltin, sob licença MIT (veja `LICENSE`). Diferenças desta
versão:

- não depende de Claude nem da extensão Claude in Chrome;
- usa só as ferramentas que o harness oferecer (busca web pública, leitura
  de página, navegador, arquivos/terminal) e declara o que realmente usou;
- instruções, referências e mensagens em pt-BR;
- regras explícitas de privacidade/LGPD: só conteúdo público, sem coletar
  dados pessoais além do handle e dos links públicos.

## Como usar no DeepSeek

O harness do DeepSeek pode variar (chat, agente com ferramentas, skills).
Use o caminho que o seu ambiente suportar:

### Opção A — o harness aceita skills/pastas de instruções

Clone este repositório para a pasta de skills do harness, mantendo a
estrutura (`SKILL.md` na raiz da pasta da skill):

```bash
git clone https://github.com/paulo707070cesar/lead-finder-deepseek
```

Depois peça, por exemplo:

```text
Use a skill lead-finder-deepseek para o site texfitas.com.br
```

### Opção B — só chat / instruções personalizadas

1. Abra `prompts/prompt-para-deepseek.md`.
2. Copie o texto inteiro e cole no DeepSeek (como instrução do agente, se
   houver esse campo, ou como primeira mensagem da conversa).
3. Troque `SEU-SITE-AQUI` pelo seu site e envie.

O prompt já embute as regras principais; se o harness permitir anexar
arquivos, anexe também `SKILL.md`, `references/browsing.md` e
`references/messages.md` para o comportamento completo.

### Opção C — harness com terminal/arquivos

Além da skill, o script monta a lista final conferindo as citações:

```bash
python3 scripts/build_list.py lead-finder/<site>-<AAAA-MM-DD>/
```

Ele gera `lead-list.html` e `lead-list.csv` na pasta indicada. Sem Python,
a skill entrega a lista em Markdown ou no chat.

## O que esperar

- O agente lê seu site, pesquisa as plataformas acessíveis publicamente e
  entrega: pessoas encontradas por plataforma, problemas mais repetidos
  nas palavras delas, exemplos com citação e mensagem, e a lista completa.
- Plataforma que exigir login sem sessão autorizada é pulada e isso é
  avisado — a skill nunca pede sua senha nem contorna bloqueios.
- Sem ferramenta de busca/leitura no harness, o agente deve pedir os links
  ou textos dos posts e trabalhar só com esse material, sem inventar
  resultados.
- **Nada é enviado automaticamente.** Você abre cada post, confere,
  ajusta a mensagem e envia uma a uma.

## Arquivos

- `SKILL.md` — instruções completas da skill.
- `references/browsing.md` — endereços de busca pública e limites por
  plataforma.
- `references/messages.md` — como escrever as mensagens.
- `scripts/build_list.py` — confere citações e gera HTML/CSV.
- `prompts/prompt-para-deepseek.md` — texto pronto para colar no DeepSeek.

## Licença e atribuição

MIT. Skill original: Maverick Maltin —
https://github.com/maverickmaltin/lead-finder. Esta adaptação mantém o
aviso de copyright e a licença em `LICENSE`. Sem afiliação com Meta,
TikTok, YouTube ou DeepSeek.
