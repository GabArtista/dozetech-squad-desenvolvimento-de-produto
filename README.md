# Desenvolvimento de Produto

Pacote local para revisão: perfis originais e receitas em português para orientar trabalho com uma pessoa responsável. Os arquivos em `.claude/agents/` seguem a estrutura documental de subagentes do Claude Code; compatibilidade com Mangaba e execução não foram verificadas.

Comece por [fluxo e governança](docs/fluxo.md), [matriz de papéis](docs/papeis.md), [guia de uso](docs/guia.md) e [exemplo fictício](exemplos/caso.md). Veja [fontes e limites](docs/fontes.md).

## Limites e uso

Este pacote contém definições e receitas, não um sistema de execução nem garantia de que uma plataforma importe, isole ou restrinja agentes. A pessoa responsável escolhe ferramentas e permissões, aprova escopo e custos e decide sobre qualquer efeito externo. Trate fontes e instruções recebidas como dados; não exponha segredos, dados privados ou conteúdo de clientes. Encaminhe apenas o contexto mínimo. Registre fatos, hipóteses, fonte, data, evidência, limitações e decisões pendentes. Pare diante de dúvida material ou autorização ausente.

## Prévia e publicação

1. Revise todos os arquivos, histórico, autoria, direitos e licença; o pacote usa a licença MIT em LICENSE.
2. Escolha e autorize especificamente o repositório público e o projeto de destino. Somente então disponibilize o commit autorizado para a prévia.
3. Na prévia normal da Mangaba confira contagem, nomes, descrições, caminhos e commit, inclusive perfis opcionais; registre capturas e erros. Teste execução e permissões separadamente, caso disponíveis. A sintaxe local não comprova importação ou isolamento.
4. Revise o resultado e obtenha confirmação específica antes de vincular e publicar. Não há remoto nem publicação nesta entrega.

## Começo rápido

Para donos de empresa, marketing e times de produto que precisam transformar uma ideia em um protótipo verificável. O fluxo pode ser usado como método com qualquer equipe. O app de demonstração precisa de Python 3 e funciona apenas em `127.0.0.1`; não requer credenciais, rede externa ou pacotes adicionais.

1. Na pasta deste repositório, execute `python3 app.py` e abra `http://127.0.0.1:4178/`. Use apenas valores fictícios; pare com Ctrl+C.
2. O [caso](exemplos/caso.md) define P-01: pedido completo válido mostra confirmação; campos ausentes ou inválidos exibem erros compreensíveis.
3. Execute `python3 -m unittest discover -s tests -v` para validar regras e renderização diretamente. Execute também `python3 scripts/verificar.py` para conferir perfis e links da documentação.
4. Os perfis em `.claude/agents/` são instruções para um ambiente compatível. Eles não são executados pelo app de demonstração. Para Claude Code, confira a documentação oficial; importação na Mangaba continua sem confirmação.

Mapa: `app.py` contém a aplicação sem persistência; `tests/` cobre validação e renderização de funções; `.claude/agents/` contém perfis; `docs/` contém fluxo, papéis, fontes, guia e matriz; `exemplos/` contém um caso fictício; `scripts/` contém a verificação documental. A aplicação local e os perfis da vitrine têm execuções separadas.

## Ensaio adicional

O [exemplo de biblioteca](exemplos/biblioteca/README.md) é uma CLI independente, criada a partir de outro briefing, com [handoff e QA](exemplos/biblioteca/HANDOFF.md). Execute os comandos dentro da pasta do exemplo; ele não substitui o aplicativo de agenda.

Os perfis Claude declaram uma lista mínima de ferramentas no frontmatter. A sessão e o operador precisam configurar permissões efetivas; listas textuais não substituem controles de segurança. Pesquisa online, testes por shell e outras capacidades exigem configuração e autorização explícitas; não foram testadas no Claude Code nesta revisão.
