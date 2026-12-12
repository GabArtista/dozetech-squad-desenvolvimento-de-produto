# Ensaio: passagem de trabalho

Briefing fictício: uma biblioteca de bairro quer registrar pedidos de reserva de livros, sem cadastro nem mensagens; livro indisponível não pode ser reservado. Este exercício não usa o app de horários.

**Produto e design → engenharia.** Um agente de produto definiu B-01: aceitar pedido para livro disponível; B-02: recusar indisponível; B-03: informar entrada inválida e recusar disponibilidade desconhecida; B-04: não coletar dados pessoais nem enviar mensagens. A entrega foi uma especificação textual com estados e critérios. A confirmação de disponibilidade não equivale a reserva real.

**Aceite simulado.** Para este exercício, considera-se aceito o escopo de uma demonstração sem persistência: ela valida e aceita o pedido somente na execução. Este aceite é uma fixture, não uma decisão de pessoa usuária. Uma biblioteca real precisaria definir persistência, identificação, concorrência e comunicação antes de operar pedidos.

**Engenharia → QA.** Um agente diferente produziu `app.py`, `README.md` e testes em diretório temporário, a partir dos critérios. A saída é uma CLI e catálogo fictício em memória. Após execução dos testes, entregou esses arquivos e os comandos ao QA.

**QA → engenharia → QA.** Um terceiro agente executou quatro testes, além de caso positivo `LIVRO-001`, negativo `LIVRO-002`, identificador desconhecido e entrada ausente. Chamou atenção para a expressão “pedido registrado”, que poderia sugerir armazenamento. Engenharia alterou a mensagem para declarar que nenhum dado foi armazenado e nenhuma reserva real foi confirmada; o QA reexecutou os quatro testes e verificou a mensagem. O resultado é uma demonstração, não comprova cadastro real, concorrência nem interface web.

Para reproduzir, consulte o README desta pasta. Os resultados não são pesquisa com usuários, execução de Claude Code ou teste de importação Mangaba.
