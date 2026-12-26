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
- **Cor:** laranja `#C9420C` preenchido só no botão da decisão; os pedidos ficam numa moldura laranja claro e o que está aberto vira folha branca dentro dela; a pendência na lista é ponto e texto. Outras ações principais em `#1B1C22`. Blocos com contorno fino `#E6E7EC`, sem sombra.
- **Identificação:** agente é o Pixel do Hub (antena, cabeça e olhos) na cor dele, com a retícula pixelada e sem acessórios; pessoa é círculo. Cor e olhos se ajustam em Configurar.
- **Ícones:** linha em tudo e sólido só no item ativo do menu; inativo mais claro que o rótulo, mínimo 3:1. Desenho simples em `SIMPLES`, uma forma e no máximo um detalhe, área útil de 16 em caixa de 24, traço 1,5. O detalhado é a biblioteca Pixel Icons.
- **Conversa:** agente escreve direto na página; pessoa fala em balão cinza. "Agente" aparece no cabeçalho e na primeira mensagem de cada agente no canal.
- **Painéis:** menu fora da folha, em cinza quase branco; lista e conversa na mesma folha branca. Menu recolhe para ícones, lista para faixa de avatares, Detalhes começa fechado. O navegador lembra a escolha.
- **Início:** Aguardando você, Pedir a um agente, Continue de onde parou, Trabalhando agora.
- **Tarefas:** raias cinza até o fim da tela, título de etapa com contagem e "+", cartão branco com tarefa, responsável e prazo.

## Aprovação
- **Pedido:** quem pede e a pergunta; a peça que será aprovada (a mensagem como vai aparecer no canal, ou o que o acesso pode e não pode); a barra de decisão. Prazo só aparece quando existe.
- **Barra:** Recusar à esquerda, Pedir ajuste e a ação principal à direita. O botão diz o que acontece ("Aprovar e enviar", "Dar acesso"). No celular a principal ocupa a linha inteira.
- **Onde:** no Início abre no lugar; na Caixa de entrada passa para o próximo depois da decisão; na conversa fica preso acima do campo.
- **Depois:** aviso com 8 segundos para desfazer; só então a decisão vale. Na conversa e em Decididos fica o registro, com ícone e texto.
- **Vai além do visual, validar com o dev:** Pedir ajuste, desfazer, prazo que expira, Do time com Lembrar, e Decididos.

## Criar agente (proposta de UX, validar com o dev)
O fluxo original não aparece nos vídeos. Do original vêm as seis áreas que o Lodi oferece, as opções de cor e olhos e o limite padrão.
1. **Descrever:** texto livre, uma área pronta ou começar do zero. Clicar numa área na conversa do Lodi monta o mesmo rascunho.
2. **Revisar:** quem é, o que faz, onde trabalha e quando pede aprovação, com prévia ao vivo ao lado. Nome e instruções são obrigatórios; nome não repete.
3. **Conversar:** cai direto na conversa com o agente, que se apresenta e sugere o primeiro pedido. Ele entra na lista, na Equipe e nos canais escolhidos.
Botão principal escuro: laranja continua só na decisão de aprovação.

## Versões (tweaks)
O botão escuro no canto inferior direito abre os tweaks, só do protótipo. Padrão: "Hub mais sério" (mesma linguagem do Hub, um pouco mais séria, 26/12). "Anterior" volta à versão minimalista sem contornos. Cada item também liga e desliga sozinho: pedido de aprovação, pedido na conversa (preso embaixo ou no meio), desenho dos ícones (simples ou detalhado), acabamento dos ícones (ativo sólido, só linha, sólidos ou preenchidos; o sólido usa sempre o desenho simples), cinza dos ícones (claro, com o ícone mais claro que o rótulo, ou escuro), blocos, ícones, item ativo do menu, campos, agentes pixelados ou lisos, e o nome no topo.
Mudança visual nova que tenha alternativa entra como tweak: classe `t-…` no CSS e uma linha em `TWEAKS`.

## Arquivos
- `fonte.html`: fonte do protótipo. Toda mudança entra aqui.
- **Nome do produto:** não escrever no repositório. O protótipo publicado é gerado fora dele: `PRODUTO="Nome" python3 agentes-chat/build.py /caminho/fora/index.html`. O nome está no documento privado.
- `build.py`: `python3 agentes-chat/build.py` gera `index.html` com os Pixel Icons e os logos usados.

São exemplo: os pedidos de aprovação (menos a conexão de IA e o acesso ao Notion), as mensagens de hoje no #general, os nomes e textos dos rascunhos de agente, a saudação da Clara e as tarefas 2 a 5. Filtros, buscas, arrastar cartões e os botões de criar são só visuais.
Por desenhar: Buscar, Atividade, Ajustes, itens do "Mais" e as abas Governança, Uso e Arquivos.
