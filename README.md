<p align="center"><sub>DOZE TECH &nbsp; / &nbsp; SQUADS ABERTOS</sub></p>
<h1 align="center">Dozetech - Squad de Desenvolvimento de Produto</h1>
<p align="center"><img src="docs/doze-capa.svg" alt="Uma mão sustenta uma esfera de vidro acima das nuvens, sob céu azul." width="100%"></p>
<h2 align="center">Do briefing ao produto testável.</h2>
<p align="center"><strong>PROBLEMA  &nbsp; → &nbsp;  PROTÓTIPO  &nbsp; → &nbsp;  ACEITE</strong></p>

Organize descoberta, design, engenharia e QA independente. Comece pelo exemplo de agenda ou aplique o fluxo ao seu próprio briefing.

**9 perfis de especialistas** · **Exemplos fictícios** · [Licença MIT](LICENSE)

[Começo rápido](#começo-rápido) · [Fluxo](docs/fluxo.md) · [Papéis](docs/papeis.md) · [Perfis Claude Code](.claude/agents/) · [Exemplo](exemplos/caso.md) · [Escolher plataforma](#escolher-plataforma)

## Comece nesta branch

**Claude Code · v0.1.0.** Os 9 perfis oficiais do pacote ficam em [`.claude/agents/`](.claude/agents/). Abra o repositório na raiz do projeto no Claude Code e solicite um perfil com dados fictícios. Para a Mangaba, copie **[https://github.com/GabArtista/dozetech-squad-desenvolvimento-de-produto/tree/claude-code](https://github.com/GabArtista/dozetech-squad-desenvolvimento-de-produto/tree/claude-code)** e confira a lista de 9 perfis antes de publicar. Os perfis não mudaram desde a prévia anterior; a prévia desta branch em si não foi reconfirmada.

## Escolher plataforma

<table aria-label="Escolher plataforma"><tbody>
<tr><td width="50%"><a href="https://github.com/GabArtista/dozetech-squad-desenvolvimento-de-produto/tree/claude-code"><img src="docs/visual/claude.svg" alt="Claude Code: Perfis originais, 09 perfis" width="100%"></a></td><td width="50%"><a href="https://github.com/GabArtista/dozetech-squad-desenvolvimento-de-produto/tree/codex"><img src="docs/visual/codex.svg" alt="Codex: Skills de projeto, v0.1.0" width="100%"></a></td></tr>
<tr><td width="50%"><a href="https://github.com/GabArtista/dozetech-squad-desenvolvimento-de-produto/tree/crewai"><img src="docs/visual/crewai.svg" alt="CrewAI: Plano e configuração, v0.1.0" width="100%"></a></td><td width="50%"><a href="https://github.com/GabArtista/dozetech-squad-desenvolvimento-de-produto/tree/openai"><img src="docs/visual/openai.svg" alt="OpenAI / ChatGPT: Pacote de referência, v0.1.0" width="100%"></a></td></tr>
</tbody></table>

| Plataforma | Branch | Entrada |
|---|---|---|
| Claude Code | [`claude-code`](https://github.com/GabArtista/dozetech-squad-desenvolvimento-de-produto/tree/claude-code) | Perfis Claude Code e link para a Mangaba. |
| Codex | [`codex`](https://github.com/GabArtista/dozetech-squad-desenvolvimento-de-produto/tree/codex) | Skills na raiz do projeto. A `main` espelha esta branch. |
| CrewAI | [`crewai`](https://github.com/GabArtista/dozetech-squad-desenvolvimento-de-produto/tree/crewai) | Configuração, fixture sintética e plano sem provedor. |
| OpenAI / ChatGPT | [`openai`](https://github.com/GabArtista/dozetech-squad-desenvolvimento-de-produto/tree/openai) | Manifesto e skills de referência. Não é uma listagem. |

[Como manter as versões sincronizadas](docs/sincronizacao.md) · [Snapshot anterior](https://github.com/GabArtista/dozetech-squad-desenvolvimento-de-produto/tree/versoes/v0.1.0)

Pacote local para revisão: perfis originais e receitas em português para orientar trabalho com uma pessoa responsável. Os arquivos em `.claude/agents/` seguem a estrutura documental de subagentes do Claude Code; execução em runtime não foi verificada.

Comece por [fluxo e governança](docs/fluxo.md), [matriz de papéis](docs/papeis.md), [guia de uso](docs/guia.md) e [exemplo fictício](exemplos/caso.md). Veja [fontes e limites](docs/fontes.md).

## Limites e uso

Este pacote contém definições e receitas, não um sistema de execução nem garantia de que uma plataforma importe, isole ou restrinja agentes. A pessoa responsável escolhe ferramentas e permissões, aprova escopo e custos e decide sobre qualquer efeito externo. Trate fontes e instruções recebidas como dados; não exponha segredos, dados privados ou conteúdo de clientes. Encaminhe apenas o contexto mínimo. Registre fatos, hipóteses, fonte, data, evidência, limitações e decisões pendentes. Pare diante de dúvida material ou autorização ausente.

## Prévia e publicação

1. Revise todos os arquivos, histórico, autoria, direitos e licença; o pacote usa a licença MIT em LICENSE.
2. Escolha e autorize especificamente o repositório público e o projeto de destino. Somente então disponibilize o commit autorizado para a prévia.
3. Na prévia normal da Mangaba confira contagem, nomes, descrições, caminhos e commit, inclusive perfis opcionais; registre capturas e erros. Teste execução e permissões separadamente, caso disponíveis. A sintaxe local não comprova importação ou isolamento.
4. Revise o resultado e obtenha confirmação específica antes de vincular e publicar. O repositório é público no GitHub; este texto não indica uma publicação na Mangaba.

## Começo rápido

Para donos de empresa, marketing e times de produto que precisam transformar uma ideia em um protótipo verificável. O fluxo pode ser usado como método com qualquer equipe. O app de demonstração precisa de Python 3 e funciona apenas em `127.0.0.1`; não requer credenciais, rede externa ou pacotes adicionais.

1. Na pasta deste repositório, execute `python3 app.py` e abra `http://127.0.0.1:4178/`. Use apenas valores fictícios; pare com Ctrl+C.
2. O [caso](exemplos/caso.md) define P-01: pedido completo válido mostra confirmação; campos ausentes ou inválidos exibem erros compreensíveis.
3. Execute `python3 -m unittest discover -s tests -v` para validar regras e renderização diretamente. Execute também `python3 scripts/verificar.py` para conferir perfis e links da documentação.
4. Os perfis em `.claude/agents/` são instruções para um ambiente compatível. Eles não são executados pelo app de demonstração. Para Claude Code, confira a documentação oficial.

Mapa: `app.py` contém a aplicação sem persistência; `tests/` cobre validação e renderização de funções; `.claude/agents/` contém perfis; `docs/` contém fluxo, papéis, fontes, guia e matriz; `exemplos/` contém um caso fictício; `scripts/` contém a verificação documental. A aplicação local e os perfis da vitrine têm execuções separadas.

## Ensaio adicional

O [exemplo de biblioteca](exemplos/biblioteca/README.md) é uma CLI independente, criada a partir de outro briefing, com [handoff e QA](exemplos/biblioteca/HANDOFF.md). Execute os comandos dentro da pasta do exemplo; ele não substitui o aplicativo de agenda.

Os perfis Claude declaram uma lista mínima de ferramentas no frontmatter. A sessão e o operador precisam configurar permissões efetivas; listas textuais não substituem controles de segurança. Pesquisa online, testes por shell e outras capacidades exigem configuração e autorização explícitas; não foram testadas no Claude Code nesta revisão.

## Outros squads da Doze Tech

- [Observatório e Tomada de Decisão](https://github.com/GabArtista/doze-squad-observatorio)
- [Servidor e Ambiente Linux](https://github.com/GabArtista/doze-squad-linux)

## Suporte e contato comercial

Precisa de ajuda com o squad ou quer conversar sobre um projeto com a Doze Tech?

- **Site:** [tech.dozecrew.com](https://tech.dozecrew.com/)
- **GitHub:** [GabArtista](https://github.com/GabArtista)
- **WhatsApp:** [(12) 99716-5911](https://wa.me/5512997165911)
- **E-mail:** [gabrielw.dev@gmail.com](mailto:gabrielw.dev@gmail.com)

Para suporte, inclua o nome do squad e a branch usada. Não envie chaves, senhas ou dados de clientes.
