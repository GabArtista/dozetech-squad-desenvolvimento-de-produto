# Ensaio de equipe — oficina fictícia de bicicletas

12/12/2026. Um especialista de especificação recebeu o briefing e elaborou a passagem de produto, design e frontend; um segundo agente revisou o resultado de forma independente como QA. Os papéis intermediários são uma proposta do especialista, não execuções separadas de agentes ou pesquisa com pessoas reais.

**Briefing:** uma oficina fictícia quer receber pedidos de atendimento pela web. O protótipo deve receber nome fictício, data e serviço, confirmar ou mostrar erros claros, sem guardar ou enviar dados.

**Produto → design → frontend:** produto delimitou pedido demonstrativo sem reserva; design definiu preencher, enviar e ver confirmação, com erro e preservação do nome; frontend mapeou “Manutenção” ao serviço fictício. Critérios: campos identificados, validação, confirmação e ausência de persistência.

**Aceite humano simulado (fixture):** a pessoa responsável aceita somente a demonstração de pedido, desde que o texto não sugira reserva efetiva. Esta frase foi criada para o ensaio; não é decisão de uma pessoa usuária.

**QA independente:** o revisor examinou código e testes, apontou que a interface valida campos, confirma sem persistir e usa “pedido validado”; não encontrou bloqueio nesse recorte. Os sete testes cobrem funções e renderização, não a rota HTTP. O relatório externo `VERIFICACAO-DOT.md` documenta Chrome headless em dois tamanhos, data passada, preservação do nome e sucesso após correção; ele não prova atuação do squad. Não houve pesquisa com usuários, teste com leitor de tela ou aceite real.

**Resultado e próximo passo:** o app existente atende ao recorte demonstrativo. Antes de usar para reservas reais, definir persistência, disponibilidade, privacidade, requisitos e testes próprios.
