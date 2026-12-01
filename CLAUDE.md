# Sýstima — cérebro do sistema

Guia curto para quem mexe no código (pessoa ou IA). **Antes de abrir arquivos grandes, consulte o grafo** (seção 1): o `src/Code.gs` tem cerca de 2.200 linhas e o `src/Index.html` cerca de 1.600, e ler os dois inteiros custa caro.

## 1. Navegar pelo grafo (Graphify)

O mapa do código está em `graphify-out/`: `graph.json`, o `GRAPH_REPORT.md` e o `graph.html` interativo. Os caminhos do grafo apontam para um espelho `.js` **com as mesmas linhas** do original:

| No grafo | Arquivo real |
|---|---|
| `servidor/Code.js` | `src/Code.gs` |
| `tela/Index.js` | `src/Index.html` (só o JavaScript; a linha N é a mesma) |
| `tela/Importar.js` | `src/Importar.html` |

```bash
pip install --break-system-packages graphifyy      # uma vez por máquina
graphify query "como a resposta do formulário vira card" --budget 800
graphify explain "entregaAcao_()"                   # o que faz e quem chama
graphify affected "salvarTarefa_()"                 # o que quebra se eu mudar isso
graphify path "doPost()" "criarTarefa_()"
graphify god-nodes --top 15
```

Depois, leia **só o trecho** com `Read offset/limit` na linha que o grafo indicar (`loc=L715`).

**Para atualizar o grafo depois de mudar o código** (rápido e sem IA): `bash tools/atualizar_grafo.sh`. Os nomes das comunidades ficam em `graphify-out/.graphify_labels.json`.

## 2. Arquitetura

Google Sheets como banco, Apps Script como servidor e um app da web de página única.

- **`src/Code.gs` (servidor).** Toda chamada da tela entra em `doPost()`/`api(acao, p, autor)`. A ordem dentro de `api` é:
  1. ações de leitura e de qualquer pessoa logada: `board`, `detalhes`, `agenda`, `chatListar`, `preferencias`, `chatEnviar`, `avatar`;
  2. bloqueio do perfil Leitor;
  3. ações administrativas: `docSalvar`, `docExcluir`, `configFundo`, `limparQuadro` e as `equipe*`;
  4. `switch` com trava (`LockService`): `criar`, `mover`, `atualizar`, `comentar`, `timer`, `entrega`, `recorrenciaAlternar`…
- **`src/Index.html` (tela).** HTML, CSS e um `<script>` grande. O estado fica em `S`; a chamada ao servidor é `call(acao, p)`. `render()` despacha para `renderKanban`, `renderLista`, `renderCal`, `renderTL`, `renderCarga`, `renderDash` ou `renderDocs`, e o detalhe da demanda é `renderDrawer()`.
- **Modo demonstração.** Fora do Apps Script (`MOCK`), `mockApi()` imita o servidor com dados fictícios. É assim que se testa localmente (Playwright em `file://`).
- **Sem escopo do Drive.** Fotos (avatar e fundo) são reduzidas no navegador e gravadas em células. Arquivos entram como links.

## 3. Dados (abas da planilha)

| Aba | Colunas / função |
|---|---|
| `Tarefas` | `CAMPOS` em ordem: id, criadoEm, titulo, categoria, status, responsavel, inicio, prazo, prioridade, etiquetas, solicitante, contato, emailSolicitante, briefing*, anexos*, checklist*, estimativa, tempoMin, timerInicio, timerAutor, eventoId, arquivada, concluidaEm, atualizadoEm, ordem, origem, entregas* (*JSON) |
| `Equipe` | A Nome · B E-mail · C Função · D Capacidade · E Perfil (Gestor/Membro/Leitor) · F PIN · G Ativo · H Gestor interino até · I Avisos por e-mail · J Resumo semanal · K Foto (data URL) |
| `Categorias` | A Nome · B Responsável · C Cor · D SLA · E Checklist (;) · F Etapas (`Captação=Pessoa; Edição`) |
| `Desdobramento` | A Ativa · B Pergunta (contém) · C Resposta contém (*) · D Categoria · E Prazo pela pergunta · F Dias antes · G Item no card · H Responsável · I A partir de |
| `Recorrentes` | `CAB_RECORRENTES` (14 colunas): Frequência Diária/Semanal/Quinzenal/Mensal/Personalizada; Dia `seg`, `15` ou `1º dom`; Prazo negativo = antecedência |
| `Chat` | ID · Data · Autor · Texto · Para (vazio = # Geral) |
| `Documentos` | ID · Título · Link · Pasta · Descrição · Adicionado por · Data |
| `Config` | `CONFIG_PADRAO` (chave/valor). Ex.: COLUNAS, DEMANDA_COLABORATIVA, COORDENADOR_DEMANDAS, RESUMO_SEMANAL, COR_FUNDO, EXIGIR_LOGIN, AGENDA_* |
| `Comentarios`, `Historico`, `Mapeamento`, `Automacoes` | auxiliares |

Colunas novas são criadas sozinhas em planilhas antigas: `shTarefas_()`, `garantirRecorrentes_()`, `abaChat_()` e as funções de preferências preenchem o cabeçalho que estiver vazio.

## 4. Fluxos principais (função de entrada → onde olhar)

- **Formulário → card.** `aoEnviarFormulario` chama `criarDoFormulario_`, que passa por `dadosDoFormulario_` e `desdobrar_` (regras com G/H/I). Depois:
  - com várias áreas, ou área que tenha etapas: `criarColaborativa_`, que gera 1 card com `entregas`, tendo `coordenador_()` como responsável;
  - com uma área só: `criarPorArea_`.
- **Entregas.** `entregaAcao_` cuida de feito, desfazer, salvar e remover. Ao concluir uma etapa, `notificarEntregas_(…,'vez')` avisa o dono da seguinte; com tudo feito, o card vai para a coluna "Revisão". `itensDaPessoa_` alimenta o resumo semanal e os alertas.
- **Recorrência.** `criarComRecorrencia_` cria a regra a partir da tela. `rotinaDiaria → gerarRecorrentes_` usa `recVence_` e `nthDia_`. Essa lógica está duplicada na tela (`recVence`, `nthDia`, `recTexto`), e as duas versões precisam ficar iguais.
- **Rotina das 7h (`rotinaDiaria`).** Roda recorrências, atrasos (`verificarAtrasos_`), arquivamento e `resumoSemanal_` (só às segundas, com trava em `PropertiesService`).
- **E-mails.** Todos passam por `enviarEmail_`. O opt-out por pessoa vem de `m.avisos`/`m.resumo` e de `semQuemDesligou_()` para as listas.
- **Chat.** `chatListar_(desde, eu)` filtra com `chatVisivel_`. As conversas individuais só aparecem para quem mandou e para quem recebeu.
- **Agenda.** `sincronizarAgenda_` convida o responsável e os donos de entregas.

## 5. Regras que já quebraram produção

1. **Minificador do Apps Script.** Ao servir a página, o Google apaga comentários e trata `/*` e `//` como comentário **até dentro de strings e atributos** (por exemplo `accept="image/*"` e `'https://…'`). Isso deixou o quadro "carregando" para sempre. Escreva links como `https:\/\/`, não use `image/*` e rode **`python3 tools/checar_minificador.py src/Index.html`** antes de toda implantação.
2. O modo demonstração **não** passa pelo minificador. Testar só nele não basta; depois de salvar no Apps Script, valide a página servida com `HtmlService.createTemplateFromFile('Index').evaluate().getContent()` + `new Function(script)`.
3. Manter `recVence`/`nthDia`/`recTexto` iguais no servidor e na tela.
4. O repositório é público: **nenhum dado de instalação real** (IDs de planilha, PINs, e-mails, nomes da equipe) entra aqui. `PLANILHA_ID` fica vazio.

## 6. Publicar numa instalação

1. Leve as mudanças ao projeto Apps Script da instalação, preservando os padrões próprios dela (`CATEGORIAS_PADRAO`, `DESDOBRAMENTO_PADRAO`, `RECORRENTES_PADRAO`, `PLANILHA_ID` e textos).
   - Pedaços que só mexem no modo demonstração podem ser ignorados.
   - No `Index.html`, o mais seguro é copiar o arquivo inteiro do repositório e reaplicar os poucos textos da instalação.
2. Para ajustes pontuais de dados (configurar abas, migrar regras), crie uma função `tmpXxx()` no fim do `Code.gs`, rode pelo editor e **apague em seguida**.
3. Em Implantar → Gerenciar implantações → editar a implantação ativa → **Nova versão**. O link não muda.
4. Gatilhos rodam o código salvo (HEAD); o app da web roda a **versão implantada**.
5. Rodar `ativarGatilhos` recria todos os gatilhos, inclusive apagando os de horário criados à mão.

## 7. Testes locais rápidos

- `node --check` numa cópia `.js` do `Code.gs`.
- Lógica do servidor: `eval` do `Code.gs` no Node, com stubs de `Utilities`, `Session`, `ScriptApp` e das funções de planilha.
- Tela: Playwright em `file:///…/src/Index.html` (modo demonstração; logins de teste Ana 1234 · Bruna 1111 · Carla 2222 · Diego 3333 · Visitante 0000). Para trocar de pessoa sem perder os dados: `S.eu=…; S.pin=…; await carregar(true)`.
