# Agentes chat: regras de design

> Este repositório é público. Nada de negócio aqui: nomes de clientes e parceiros, prazos, planos e atas ficam no documento privado do Johnson. Pedir a ele no começo da sessão.

## Regras do Johnson
- Só criar ou alterar com a diretiva dele.
- Manter a estrutura do original; mudar o visual.
- Linguagem minimalista e corporativa: foco no que importa e clareza do que fazer primeiro.
- Painel recolhido fica na própria região, e o botão não muda de lugar.
- Toda seção tem título com cara de título.

## O que está definido
- **Tipografia:** Funnel Display (títulos) e Funnel Sans. Tamanhos 30 página, 20 seção, 16 e 14 conteúdo, 12 apoio. 600 em títulos e no pedido de aprovação, 500 em nomes e ações, 400 no resto.
- **Espaço:** múltiplos de 4; 48 entre seções, 12 entre título e conteúdo.
- **Raios:** 16 folha e cartão, 10 controles.
- **Cor:** laranja `#C9420C` só em dois sinais: o ponto de pendência e o botão da decisão. O pedido usa o mesmo cartão branco do resto, sem fundo laranja; na conversa ele se destaca pela faixa "Aguardando a sua aprovação" e por uma sombra leve. Links de "Ver todos" em cinza; azul só em link dentro de texto e em respostas. Outras ações principais em `#1B1C22`. Blocos com contorno fino `#E6E7EC`, sem sombra.
- **Identificação:** agente é o Pixel do Hub (antena, cabeça e olhos) na cor dele, com a retícula pixelada e sem acessórios; pessoa é círculo. Cor e olhos se ajustam em Configurar. Alinhar sempre pela cabeça, com a antena sobrando para cima (regra na `.av.ag`).
- **Ícones:** linha em tudo e sólido só no item ativo do menu; inativo mais claro que o rótulo, mínimo 3:1. Padrão boleado em `BOLEADOS`: as mesmas formas com cantos em curva, sem perder a ponta do lápis, o bico da casa e a dobra do documento. Base simples em `SIMPLES`, uma forma e no máximo um detalhe, área útil de 16 em caixa de 24, traço 1,5. O detalhado é a biblioteca Pixel Icons.
- **Conversa:** no canal e na thread, o agente responde num bloco com a cor dele em tom claro e sempre leva "Agente" ao lado do nome; pessoa é texto direto na página; as suas mensagens ficam à direita, em cinza. Na conversa direta, o agente escreve direto na página.
- **Eixo:** o título e o conteúdo começam no mesmo ponto em todas as telas, a 40 px da lista. Nada de coluna centralizada.
- **Uma linha por pessoa e agente:** nome à esquerda e, à direita, só o que pede atenção (Aguarda você, Trabalhando).
- **Largura:** mensagens, pedido de aprovação e campo ocupam a conversa de ponta a ponta (24 px de margem) e acompanham os painéis abrindo e recolhendo. Só o texto corrido e os cartões param em 720 px, para a linha não ficar longa demais.
- **Lista:** Canais, Pessoas e Agentes em grupos separados, cada um com o seu "+". Pessoas vem antes por ser a lista curta: assim os dois grupos aparecem sem rolar. Cada grupo recolhe pelo título e o navegador lembra. Recolhido, deixa à vista só a conversa aberta e, no título, quantas novidades ou pedidos há dentro. O painel de detalhes do canal segue os mesmos grupos.
- **Menu:** sem submenu. Tudo a um clique, em grupos: o dia (Início, Conversas, Tarefas, Calendário), conteúdo (Drive, Wiki, Painéis), agentes (Equipe, Skills, Apps, Código) e, embaixo, Atividade, Gerenciador de tarefas e Ajustes. "Personalizar menu" fica em Ajustes. Os itens encolhem até 42 px para caber sem rolar em janelas de 720 px. No celular o "Mais" continua.
- **Superfícies:** menu e lista no mesmo tom claro (`#FAF9F8`), uma linha `#F1EFED` entre as três áreas (menu, lista e conversa). Neutros levemente quentes. Na área de trabalho inteira (páginas, conversa, detalhes e gaveta do agente), o fundo é `#FCFBFA` e o card é branco, com contorno quase invisível e 1px de sombra embaixo; tweak "Cards e fundo" (só contorno, sombra leve, sombra média). Fora isso, sombra só no campo de mensagem e no que flutua. Tokens em `.t-su`.
- **Campo de mensagem:** parado mostra duas linhas e as ferramentas; ao focar abre seis linhas e a formatação, e cresce até 440 px. Com pedido de aprovação preso ou janela baixa (até 820 px), abre menos, para a conversa não sumir. Negrito, itálico, riscado, link, listas, citação, código, bloco de código, anexo, emoji e menção com @. Enter envia, Shift + Enter pula linha; em lista, citação e bloco, Enter continua o texto. O rascunho fica guardado por conversa. Colar entra como texto simples. Anexo mostra só o nome; ditar é só visual. No produto, usar um editor de texto pronto.
- **Sem avisos de "exemplo" na tela:** o que é ilustrativo fica listado só aqui.
- **Painéis:** Menu recolhe para ícones, lista para faixa de avatares, Detalhes começa aberto, como no original. O navegador lembra a escolha.
- **Detalhes:** capa pixelada na cor do agente (neutra para pessoas), avatar em moldura branca com o status, nome e função. "Computador" recolhe e mostra a tela do agente: papel de parede na cor dele e, quando trabalha, a janela com a tarefa. Assistir e Assumir são só visuais: o original não aparece aberto.
- **Topo da conversa:** nome, função, responsável e a IA que o agente usa.
- **Dicas:** todo botão, página, aba, menu e seletor tem dica. Ela diz o que acontece ao clicar, ou o que a linha compacta não mostra (o que o agente pergunta, no que trabalha, a última mensagem); só repete o rótulo quando o botão é ícone sem texto. Meio segundo de espera na primeira, na hora ao passar para o vizinho, quase um segundo em linhas e cartões grandes. No menu e na lista abre à direita; nas ferramentas e na barra de decisão, para cima; no resto, para baixo. Aparece com o foco do teclado, some com Esc, clique ou rolagem, e não existe no toque. Textos em `PAG`, `DIC`, `DSEL` e `DSUM`; botão novo entra ali.
- **Início em painel (tweak "Início", padrão):** faixa de quatro números neutros (Aguardando você, Agentes trabalhando, Tarefas concluídas, Mensagens novas), cada um abre a tela dele. À esquerda, a coluna larga: pedidos de aprovação e conversas recentes. À direita: quem trabalha, ações dos agentes na semana e tarefas de hoje. "Peça algo a um agente" fica fixo embaixo, com a escolha do agente. Laranja só no pedido; o gráfico é cinza, com hoje em preto. Os números saem dos mesmos dados das outras telas; só os seis dias anteriores do gráfico são exemplo (`SEMANA`). Abaixo de 680 px de conteúdo vira uma coluna.
- **Outras direções do Início (mesmo tweak):** todas usam os mesmos dados e caem no painel simples quando o espaço está vazio.
  - *Métricas:* quatro números que são as abas de um gráfico grande, comparado com a semana passada; embaixo, os pedidos e quem mais agiu. Preenchimento em retícula de pixels. Setas do teclado percorrem os dias.
  - *Blocos:* cada número com o seu gráfico, em pixels ou barra segmentada; mapa da semana por agente, na cor de cada um.
  - *Mosaico:* cartões brancos sobre o tom da lista, gráfico até a borda, o mês em calendário e o cartão escuro com o que pede decisão.
  - Dados de exemplo: `ACOES`, `SEMANA`, `DEZ` e os valores em `METR()`; o dia de hoje sai de `FEITO`, `PED` e `QUADRO`.
- **Sinal de pendência (tweak):** só a cor no número ou no texto (padrão), pixels em degrau, ícone de relógio com contador preenchido, ou a bolinha. Sem bolinha, o avatar da lista perde o ponto que repetia o texto ao lado.
- **Início em coluna única ("Sem dashboard"):** Aguardando você, Pedir a um agente, Continue de onde parou, Trabalhando agora.
- **Figura do agente:** a caixa conta a antena (proporção 40 por 46), nunca só o corpo. Folga mínima de 5px em cima e embaixo na lista e de 10px dentro de card; a linha centraliza a figura inteira.
- **Listas e tabelas:** sempre dentro de card. A linha apontada pinta de ponta a ponta (`--pas`).
- **Títulos da lista:** Canais, Pessoas e Agentes têm ícone e o mesmo tamanho dos itens (14, peso 500), no eixo da Caixa de entrada. Os itens recuam 16px sob o título. 28px por linha (34px quando tem avatar), 10px entre grupos, avatar de 20px (no celular, 40px por linha). A seta de recolher só aparece ao apontar ou com o grupo fechado. Com a lista recolhida ficam só os ícones das seções e os avatares, nunca texto cortado; clicar no ícone da seção abre a lista. Tweak "Títulos da lista".
- **Tom suave:** rótulo `#605D5A`, texto de apoio `#716E6B`, ícone `#8C8885`, linhas `#F1EFED`. Título, número e o que tem novidade seguem escuros. Não clarear mais: `#716E6B` já está perto do mínimo de 4,5:1 e o ícone, de 3:1. Tweak "Rótulos, ícones e linhas".
- **Hover:** o que é clicável responde, o que já está escolhido não. Linha e botão escurecem o fundo, card que se move ou abre ganha sombra, campo escurece o contorno. Só com mouse. Linha de tabela também acende, para guiar a leitura.
- **Mover tarefas:** arrastar entre etapas e dentro da mesma etapa. A vaga mostra onde a tarefa cai, os outros cartões abrem espaço e o quadro rola sozinho perto da borda. Mudou de etapa, aparece o aviso com Desfazer; Esc devolve. No toque, segurar 0,25 s. No teclado: Espaço pega, setas movem, Espaço solta. Os números do Início acompanham.
- **Tarefas:** raias cinza até o fim da tela, título de etapa com contagem e "+", cartão branco com tarefa, responsável e prazo.

## Conteúdo "Em uso" (tweak, padrão)
Um dia de trabalho de exemplo, para ver o sistema cheio: quatro agentes além da Clara, três canais, conversas, tarefas, arquivos, departamentos e atividade. As histórias se repetem entre as telas; clientes, números e falas são fictícios. "Vazio" volta ao espaço como estava no Demo. Dados em `povoa()`.
- **Conversa (thread):** nasce de uma mensagem do canal, como o original descreve. Embaixo da mensagem: quem respondeu, quantas respostas e a última; se um agente está trabalhando ali, diz isso. Abre no painel ao lado; Esc fecha. "Conversas" lista todas.
- **Trabalhando:** ponto azul no avatar, linha com etapa no Início e em Atividade, e a lista de etapas na conversa do agente. Abrir a do Leo mostra o trabalho terminar e virar pedido de aprovação.
- **Validar com o dev:** painel da conversa, etapas do trabalho, Atividade e Departamentos não aparecem abertos nos vídeos.

## Aprovação
- **Pedido:** quem pede e a pergunta; a peça que será aprovada (a mensagem como vai aparecer no canal, ou o que o acesso pode e não pode); a barra de decisão. Prazo só aparece quando existe.
- **Barra:** Recusar à esquerda, Pedir ajuste e a ação principal à direita. O botão diz o que acontece ("Aprovar e enviar", "Dar acesso"). No celular a principal ocupa a linha inteira.
- **Onde:** no Início abre no lugar; na Caixa de entrada passa para o próximo depois da decisão; na conversa fica preso acima do campo.
- **Depois:** aviso com 8 segundos para desfazer; só então a decisão vale. Na conversa e em Decididos fica o registro, com ícone e texto.
- **Vai além do visual, validar com o dev:** Pedir ajuste, desfazer, prazo que expira, Do time com Lembrar, e Decididos.

## Criar agente
Estrutura do original (vídeo de 26/12): janela de 3 passos com a prévia ao lado, e a lista "Para começar" na primeira mensagem do agente.
1. **Como começar:** do zero ou um dos 13 modelos, em 3 grupos. Passar o mouse mostra a prévia.
2. **IA e apps:** conta, modelo e esforço; sem IA o agente fica dormindo (olhos fechados). "Conectar uma IA" é a mesma janela na criação e na conversa.
3. **Do seu jeito:** o que faz, nome (gera o @), função e aparência. "Criar" só liga com descrição e nome que não repete, e leva o nome no botão.
- **Prévia:** fundo pixelado na cor do agente, sem cenário nem acessórios.
- **Exemplo ou proposta:** falas dos modelos (menos Atlas, Nina e Mila), nomes genéricos na lista de modelos de IA, conteúdo de "Como funciona", "Aparência" e "Escolher apps", que não aparecem abertos no vídeo. Fechar guarda o rascunho; Cancelar descarta.

### Versão rápida (tweak "Criar agente", padrão)
Proposta de UX, validar com o dev. Meta: até 1 minuto entre abrir a janela e o primeiro pedido.
- **Uma pergunta só:** o que ele vai fazer. Nome, função, IA, apps e aprovação chegam preenchidos e se ajustam ali mesmo; o que a pessoa muda na mão não é trocado depois.
- **Ou um pronto:** cada modelo mostra a tarefa, não o nome próprio. Áreas de negócio antes das técnicas.
- **Sem espera:** usa a conta de IA do time quando a pessoa não tem a sua. Enter cria.
- **Nascimento (1,75 s):** o agente sai da prévia, acorda no centro com "já está no time", vai para a lista e só então a conversa abre. Clique ou tecla pula; com movimento reduzido não há deslocamento.
- **Conversa:** primeiro pedido no topo; apps e canal viram ajuste, não lista de tarefas.
- **Resposta:** o agente mostra o que está fazendo, entrega e, se for publicar, pede aprovação pelo mesmo componente. Aprovar publica no canal; pedir ajuste traz um pedido novo; com a regra "nunca", publica direto. Sem IA, a conversa oferece conectar. Conteúdo de exemplo.
- **Configurar:** agente criado abre as mesmas abas da Clara; nome, função, instruções, apps, aprovação e quem conversa se editam ali. "Tirar do time" tem desfazer.
- **Trazer de outro app:** a mesma tela, com as instruções coladas; nome, função e apps saem do texto. Proposta: o original não aparece aberto.
- "Ajustar tudo" abre os passos do original com o que já foi preenchido.

## Versões (tweaks)
O botão escuro no canto inferior direito abre os tweaks, só do protótipo. Padrão: "Hub mais sério" (mesma linguagem do Hub, um pouco mais séria, 26/12). "Anterior" volta à versão minimalista sem contornos. Cada item também liga e desliga sozinho: pedido de aprovação (sinal laranja, fundo laranja ou branco), pedido na conversa (preso embaixo ou no meio), desenho dos ícones (boleado, simples ou detalhado), acabamento dos ícones (ativo sólido, só linha, sólidos ou preenchidos; o sólido usa sempre o desenho simples), cinza dos ícones (claro, com o ícone mais claro que o rótulo, ou escuro), blocos, ícones, item ativo do menu, campos, agentes pixelados ou lisos, itens do "Mais" (no menu ou no submenu), resposta do agente no canal (na cor dele ou só texto), agentes e pessoas na lista (separados ou juntos), superfícies (dois tons ou folha única), campo de mensagem (completo ou uma linha), largura da conversa (cheia ou centralizada), Início (sem dashboard, painel, métricas, blocos ou mosaico), sinal de pendência, pessoas e agentes na lista (uma ou duas linhas), e o nome no topo.
Mudança visual nova que tenha alternativa entra como tweak: classe `t-…` no CSS e uma linha em `TWEAKS`.

## Arquivos
- `fonte.html`: fonte do protótipo. Toda mudança entra aqui.
- **Nome do produto:** não escrever no repositório. O protótipo publicado é gerado fora dele: `PRODUTO="Nome" python3 agentes-chat/build.py /caminho/fora/index.html`. O nome está no documento privado. Fotos de pessoas seguem a mesma regra: `FOTOS=/pasta/fora` no mesmo comando; no repositório ficam as iniciais.
- `build.py`: `python3 agentes-chat/build.py` gera `index.html` com os Pixel Icons e os logos usados.

São exemplo: os pedidos de aprovação (menos a conexão de IA e o acesso ao Notion), as mensagens de hoje no #general, as falas da maioria dos modelos de agente, a saudação da Clara e as tarefas 2 a 5. Filtros, buscas e os botões de criar são só visuais.
Por desenhar: Buscar, Atividade, Ajustes, itens do "Mais" e as abas Governança, Uso e Arquivos.
