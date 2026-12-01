# Graph Report - systima  (2026-12-01)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 345 nodes · 1263 edges · 17 communities
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 14 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `b3700d2f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- Tela: visões (quadro, calendário, linha do tempo, carga, dashboard) e datas
- Servidor: criação de demandas (formulário, desdobramento, colaborativa, recorrências)
- Servidor: e-mails, automações, alertas, resumo semanal, agenda e entregas
- Tela: nova demanda, notificações no navegador, fundo do quadro
- Servidor: rotina diária, mapeamento do formulário, detalhes e menu da planilha
- Tela: login, carregamento, comunicação com o servidor e equipe
- Tela: modais, avisos (toast), documentos, chat e ações de entrega
- Tela: cards do kanban, drawer e formulários (HTML)
- Servidor: utilitários de planilha, histórico, chat e documentos
- Tela de importação (Importar.html: Trello/CSV)
- Servidor: instalação, gatilhos, PINs e importação de respostas
- Servidor: gravar/alterar tarefas, permissões e cronômetro
- Servidor: API (doPost/api), board e chat
- Tela: chat (conversas, não lidas, envio)
- Tela: detalhe da demanda (drawer), permissões e recorrentes
- Tela: edição de campos, checklist, anexos e arrastar cards
- Tela: avatar, foto de perfil e preferências de e-mail

## God Nodes (most connected - your core abstractions)
1. `api()` - 33 edges
2. `esc()` - 30 edges
3. `cfg_()` - 28 edges
4. `call()` - 28 edges
5. `render()` - 26 edges
6. `toast()` - 26 edges
7. `renderDrawer()` - 25 edges
8. `norm_()` - 24 edges
9. `carregar()` - 22 edges
10. `ss_()` - 22 edges

## Surprising Connections (you probably didn't know these)
- `ligarDnD()` --indirect_call--> `render()`  [INFERRED]
  tela/Index.js → tela/Index.js  _Bridges community 0 → community 15_
- `render()` --indirect_call--> `renderDocs()`  [INFERRED]
  tela/Index.js → tela/Index.js  _Bridges community 0 → community 6_
- `render()` --indirect_call--> `renderKanban()`  [INFERRED]
  tela/Index.js → tela/Index.js  _Bridges community 0 → community 7_
- `board_()` --indirect_call--> `recClient_()`  [INFERRED]
  servidor/Code.js → servidor/Code.js  _Bridges community 1 → community 12_
- `renderChatTela()` --calls--> `addDias()`  [EXTRACTED]
  tela/Index.js → tela/Index.js  _Bridges community 0 → community 13_

## Import Cycles
- None detected.

## Communities (17 total, 0 thin omitted)

### Community 0 - "Tela: visões (quadro, calendário, linha do tempo, carga, dashboard) e datas"
Cohesion: 0.15
Nodes (36): addDias(), atualizarRep(), carregarAgenda(), cat(), chipPrazo(), concluida(), diasEntre(), dSem() (+28 more)

### Community 1 - "Servidor: criação de demandas (formulário, desdobramento, colaborativa, recorrências)"
Cohesion: 0.15
Nodes (32): alternarRecorrencia_(), briefingDaParte_(), categorias_(), combinarCategoria_(), criarColaborativa_(), criarComRecorrencia_(), criarDoFormulario_(), criarPorArea_() (+24 more)

### Community 2 - "Servidor: e-mails, automações, alertas, resumo semanal, agenda e entregas"
Cohesion: 0.20
Nodes (31): blocoTarefa_(), cfg_(), condicao_(), coordenador_(), dataBr_(), doGet(), emailsCoordenacao_(), entregaAcao_() (+23 more)

### Community 3 - "Tela: nova demanda, notificações no navegador, fundo do quadro"
Cohesion: 0.12
Nodes (26): abrir(), alternarTema(), bip(), chaveU(), criarNova(), detectarNovas(), DSEM, DSEM_NOME (+18 more)

### Community 4 - "Servidor: rotina diária, mapeamento do formulário, detalhes e menu da planilha"
Cohesion: 0.08
Nodes (26): ABA, adivinharCampo_(), arquivarAntigas_(), AUTOMACOES_PADRAO, briefingDaDescricao_(), CAB_DOCS, CAB_PREFS, CAB_RECORRENTES (+18 more)

### Community 5 - "Tela: login, carregamento, comunicação com o servidor e equipe"
Cohesion: 0.15
Nodes (22): abrirEquipe(), aplicarPendentes(), call(), carregar(), comentar(), confirmarDelegar(), entrar(), eqAcao() (+14 more)

### Community 6 - "Tela: modais, avisos (toast), documentos, chat e ações de entrega"
Cohesion: 0.16
Nodes (22): abrirFundo(), agoraLocal(), aplicarFundo(), atualizarBtnEquipe(), cancelarFundo(), confirmarExcluirDoc(), ehFoto(), entregaOp() (+14 more)

### Community 7 - "Tela: cards do kanban, drawer e formulários (HTML)"
Cohesion: 0.15
Nodes (20): abrirDoc(), abrirEntrega(), abrirLimpeza(), abrirNova(), cardHTML(), checkProg(), confirmarRemover(), donos() (+12 more)

### Community 8 - "Servidor: utilitários de planilha, histórico, chat e documentos"
Cohesion: 0.25
Nodes (18): abaChat_(), abaDocs_(), agora_(), chatEnviar_(), comentar_(), criarAba_(), docExcluir_(), docSalvar_() (+10 more)

### Community 9 - "Tela de importação (Importar.html: Trello/CSV)"
Cohesion: 0.25
Nodes (14): buscarApi(), erro(), esc(), importar(), lerArquivo(), lsGet(), norm(), normalizar() (+6 more)

### Community 10 - "Servidor: instalação, gatilhos, PINs e importação de respostas"
Cohesion: 0.22
Nodes (15): abaRespostas_(), abrirImportacaoTrello(), alerta_(), aoEnviarFormulario(), ativarGatilhos(), configurarPlanilha(), enviarResumoSemanalAgora(), gerarPins_() (+7 more)

### Community 11 - "Servidor: gravar/alterar tarefas, permissões e cronômetro"
Cohesion: 0.24
Nodes (14): agenda_(), alterar_(), buscarTarefa_(), checarPermissao_(), gravarCampo_(), inserirTarefa_(), limparQuadro_(), linhaDe_() (+6 more)

### Community 12 - "Servidor: API (doPost/api), board e chat"
Cohesion: 0.21
Nodes (13): agendaEventos_(), api(), autenticar_(), board_(), chatInfo_(), chatLinhas_(), chatListar_(), chatVisivel_() (+5 more)

### Community 13 - "Tela: chat (conversas, não lidas, envio)"
Cohesion: 0.23
Nodes (13): abrirChat(), abrirConversa(), badgeChat(), chaveLido(), convDe(), fecharChat(), fonteChat(), lidos() (+5 more)

### Community 14 - "Tela: detalhe da demanda (drawer), permissões e recorrentes"
Cohesion: 0.26
Nodes (13): abrirRecorrentes(), alternarRec(), fecharDrawer(), fmtMin(), gestor(), gestorDoCard(), hl(), perfil() (+5 more)

### Community 15 - "Tela: edição de campos, checklist, anexos e arrastar cards"
Cohesion: 0.33
Nodes (11): addAnexo(), addItem(), checkItem(), delAnexo(), delItem(), ligarDnD(), pendAdd(), pendFim() (+3 more)

### Community 16 - "Tela: avatar, foto de perfil e preferências de e-mail"
Cohesion: 0.31
Nodes (9): atualizarEu(), av(), corPessoa(), enviarAvatar(), fotoDe(), iniciais(), menuEu(), salvarAvatar() (+1 more)

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `api()` connect `Servidor: API (doPost/api), board e chat` to `Servidor: criação de demandas (formulário, desdobramento, colaborativa, recorrências)`, `Servidor: e-mails, automações, alertas, resumo semanal, agenda e entregas`, `Servidor: rotina diária, mapeamento do formulário, detalhes e menu da planilha`, `Servidor: utilitários de planilha, histórico, chat e documentos`, `Servidor: gravar/alterar tarefas, permissões e cronômetro`?**
  _High betweenness centrality (0.003) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `render()` (e.g. with `ligarDnD()` and `renderCal()`) actually correct?**
  _`render()` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `Tela: visões (quadro, calendário, linha do tempo, carga, dashboard) e datas` be split into smaller, more focused modules?**
  _Cohesion score 0.14761904761904762 - nodes in this community are weakly interconnected._
- **Why does `esc()` connect `Tela: cards do kanban, drawer e formulários (HTML)` to `Tela: visões (quadro, calendário, linha do tempo, carga, dashboard) e datas`, `Tela: nova demanda, notificações no navegador, fundo do quadro`, `Tela: login, carregamento, comunicação com o servidor e equipe`, `Tela: modais, avisos (toast), documentos, chat e ações de entrega`, `Tela: chat (conversas, não lidas, envio)`, `Tela: detalhe da demanda (drawer), permissões e recorrentes`, `Tela: avatar, foto de perfil e preferências de e-mail`?**
  _High betweenness centrality (0.003) - this node is a cross-community bridge._
- **Should `Tela: nova demanda, notificações no navegador, fundo do quadro` be split into smaller, more focused modules?**
  _Cohesion score 0.11954022988505747 - nodes in this community are weakly interconnected._
- **Why does `call()` connect `Tela: login, carregamento, comunicação com o servidor e equipe` to `Tela: visões (quadro, calendário, linha do tempo, carga, dashboard) e datas`, `Tela: nova demanda, notificações no navegador, fundo do quadro`, `Tela: modais, avisos (toast), documentos, chat e ações de entrega`, `Tela: chat (conversas, não lidas, envio)`, `Tela: detalhe da demanda (drawer), permissões e recorrentes`, `Tela: edição de campos, checklist, anexos e arrastar cards`, `Tela: avatar, foto de perfil e preferências de e-mail`?**
  _High betweenness centrality (0.002) - this node is a cross-community bridge._
- **Should `Servidor: rotina diária, mapeamento do formulário, detalhes e menu da planilha` be split into smaller, more focused modules?**
  _Cohesion score 0.0812807881773399 - nodes in this community are weakly interconnected._