---
name: lead-finder-deepseek
description: Encontra, em publicações públicas de redes sociais, pessoas que disseram precisar do que um negócio vende; registra as palavras exatas com link da fonte e prepara mensagens que o próprio usuário revisa e envia. Somente leitura — nunca envia, comenta, curte, segue ou manda DM. Use quando o usuário informar um site (ou descrever o negócio) e pedir leads, clientes ou compradores em redes sociais.
---

# Lead Finder — versão DeepSeek (pt-BR)

Adaptação para o harness do DeepSeek da skill `lead-finder`, de Maverick
Maltin (https://github.com/maverickmaltin/lead-finder), sob licença MIT.
Não depende de Claude, Claude in Chrome nem de nenhum navegador específico:
usa apenas as ferramentas que o harness oferecer (busca web, leitura de
página, navegador, arquivos e terminal, quando existirem).

## Regras que nunca mudam

1. **Somente leitura.** Nunca envie mensagem, DM, comentário ou resposta;
   nunca curta, siga, salve ou compartilhe. Nem se o usuário pedir: explique
   que a skill só prepara a lista e as mensagens, e quem envia é ele, uma a
   uma, após revisar. Disparo automático pode violar regras das plataformas,
   leis de spam/proteção de dados (no Brasil, LGPD) e derrubar a conta.
2. **Só conteúdo público.** Leia apenas posts e comentários visíveis a
   qualquer pessoa. Pule grupos privados e qualquer coisa que pareça
   privada. Nunca peça nem digite senha, nunca contorne login, CAPTCHA,
   paywall ou bloqueio da plataforma. Se a plataforma exigir login e o
   harness não tiver sessão autorizada do usuário, pule a plataforma e diga
   isso no relatório.
3. **Palavras exatas, com link.** Toda citação deve ser cópia literal do
   texto da pessoa, acompanhada do link do post/comentário. Nunca invente,
   junte ou "melhore" uma citação. Sem texto verificável, a pessoa não
   entra na lista. Categoria sem fala correspondente fica vazia.
4. **Gente de verdade com necessidade real.** Pule criadores, empresas,
   vendedores, concorrentes, bots, contas do próprio negócio e quem não
   esteja pedindo ajuda ou reclamando do problema que o negócio resolve.
   Exclua quem pareça ter menos de 18 anos.
5. **Nada de dados pessoais além do público.** Registre só nome/handle
   público, link do perfil e link do post. Não colete e-mail, telefone,
   endereço ou qualquer dado que a pessoa não tenha publicado no próprio
   post. Não monte perfil de ninguém cruzando plataformas.

## Passo 1 — Verifique as ferramentas do harness

Antes de prometer qualquer busca, confirme o que esta sessão realmente tem:

- **Busca web pública** e/ou **leitura de página por URL**: caminho padrão.
- **Navegador controlável** (se o harness oferecer): pode ser usado apenas
  para abrir e ler páginas públicas, em ritmo humano, uma por vez.
- **Arquivos/terminal**: para salvar `leads.json` e rodar o script da lista.

Se não houver busca nem leitura de página, **não invente resultados**: peça
ao usuário os links ou textos dos posts que ele quer analisar e trabalhe só
com esse material, deixando claro que não houve busca automática.

Nunca afirme que "navegou", "rolou o feed" ou "viu comentários" se a
ferramenta usada foi apenas busca/leitura de página — descreva o que foi
feito de verdade.

## Passo 2 — Entenda o negócio

A partir do site informado (página inicial e, se houver, Sobre, Serviços,
Preços ou Loja) ou da descrição do usuário, anote de forma breve:

- o que o negócio vende (inclusive se for gratuito: newsletter, guia, aula);
- quem compra (situação, faixa etária, cidade/região se for local);
- os problemas que resolve, nas palavras de quem reclama, não no marketing;
- o que o comprador gostaria de ter e o que costuma travar a compra
  (preço, confiança, tempo, "isso é para mim?");
- nome do responsável, se o site mostrar (para assinar mensagens);
- oferta gratuita real, se existir no site — nunca invente preço, desconto
  ou benefício;
- contas sociais do próprio negócio, para excluí-las dos resultados.

Resuma em uma frase para o usuário ("Você vende X para Y, então vou procurar
quem reclama de Z") e continue sem pedir permissão a cada etapa.

## Passo 3 — Pesquise as plataformas

Leia `references/browsing.md` antes de começar: traz os endereços de busca
pública de cada plataforma e os limites de leitura.

Ordem sugerida: TikTok, YouTube, Instagram, Facebook. Para cada uma:

1. Faça 2 buscas curtas (2 a 5 palavras) com termos que um comprador
   digitaria ou que um criador usaria no título; negócio local: inclua a
   cidade. Em pt-BR quando o público for brasileiro.
2. Abra até 3 posts/vídeos bem centrados no problema e com comentários
   públicos. Pule posts do próprio negócio, celebridades gigantes e posts
   do tipo "comente PALAVRA que eu mando" (os comentários são só a palavra).
3. Leia os comentários públicos disponíveis. É neles que costuma estar
   quem pede ajuda, diz onde travou, o que queria que existisse ou por que
   ainda não comprou.
4. Achou alguém que se encaixa, registre na hora (Passo 4): nome/handle,
   link do perfil, link do post e o texto **exato**.

Limites: cerca de 12 posts no total é suficiente. Ritmo de pessoa, sem
rajadas de requisições. Plataforma que não carregar ou exigir login: anote
e siga para a próxima. Conte ao usuário o progresso em linguagem simples
("Achei 4 pessoas no TikTok, indo para o YouTube...").

## Passo 4 — Registre e escreva as mensagens

Crie a pasta de trabalho `lead-finder/<nome-do-site>-<AAAA-MM-DD>/`.
Uma entrada por pessoa; se ela aparecer duas vezes, fique com o comentário
mais forte.

Classifique as citações literais em três listas (lista vazia é aceitável):

- `problem`: maior problema/frustração;
- `wish`: o que ela queria ter ou está procurando;
- `objection`: o que trava a compra ou a ação (preço, confiança, tempo…).

Leia `references/messages.md` e escreva **uma mensagem por pessoa**, a
partir das palavras dela, indicando onde enviar (`send_how`). Salve
`<pasta>/leads.json`:

```json
{
  "business": {"name": "...", "website": "https://...", "sells": "...", "buyers": "..."},
  "leads": [
    {
      "source": {"platform": "tiktok", "kind": "comment", "author": "@nome",
                 "author_url": "https://www.tiktok.com/@nome",
                 "url": "link do post ou comentário", "posted": "",
                 "text": "comentário completo, copiado exatamente",
                 "on": {"author": "@criador", "text": "título curto do post"}},
      "problem": ["..."], "wish": ["..."], "objection": ["..."],
      "why": "Uma frase sobre por que ela se encaixa",
      "message": "...", "send_how": "Responder ao comentário dela no vídeo do TikTok"
    }
  ]
}
```

`platform` é um de `instagram`, `tiktok`, `facebook`, `youtube`. `posted`
pode ficar vazio se a página só mostrar "há 3 sem." ou similar.

## Passo 5 — Monte a lista e entregue

Se houver terminal com Python 3, rode:

```bash
python3 scripts/build_list.py <pasta>
```

O script confere se cada citação aparece literalmente no texto registrado
e gera `lead-list.html` (botões "Abrir post" e "Copiar mensagem") e
`lead-list.csv` (planilha). Se ele apontar citação divergente, copie de
novo exatamente da fonte e rode outra vez — nunca ajuste a citação para
"passar". Sem Python, entregue a mesma lista como tabela em
`<pasta>/lead-list.md` ou direto no chat.

Resumo final ao usuário, curto e em pt-BR:

- quantas pessoas por plataforma (e quais plataformas foram puladas e por quê);
- os 3 ou 4 problemas mais repetidos, nas palavras das pessoas;
- 2 ou 3 exemplos, com citação e começo da mensagem;
- encerramento obrigatório: "Nada foi enviado. Abra cada post, confira se a
  pessoa ainda faz sentido, ajuste a mensagem e envie você mesmo."

Se ninguém se encaixar, diga com honestidade, mostre o que foi buscado e
sugira outro ângulo. Nunca complete a lista com gente que não pediu nada.
