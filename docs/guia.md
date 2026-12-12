# Guia de uso e adaptação

## Do zero: briefing até app mínimo

Use este briefing fictício como entrada: “Uma oficina precisa receber pedidos de horário. Demonstre um formulário local com nome, data e serviço. Pedido completo válido recebe confirmação; dados inválidos devem gerar mensagens claras. Não salve nem envie dados.” O produto final observável é o formulário executável em `http://127.0.0.1:4178/`, com confirmação ou erros por campo. A aplicação guarda o pedido somente na memória da requisição.

Na pasta deste repositório, execute `python3 app.py`. Preencha com `Pessoa Exemplo`, uma data futura e “Revisão”. Depois envie campos vazios e confira as mensagens. Encerre com Ctrl+C. Para testar regras e renderização diretamente, execute `python3 -m unittest discover -s tests -v`; os testes usam datas fixas e não iniciam servidor. A verificação da rota HTTP e da interface no navegador é separada e requer iniciar o app como descrito acima.

Critérios observáveis: P-01 formulário GET acessível em loopback e apresenta campos rotulados; P-02 entrada válida produz confirmação sem persistir; P-03 nome ausente/long demais, data ausente/inválida/passada e serviço desconhecido recebem erro; P-04 conteúdo inserido pelo usuário é escapado e a entrada não aparece no log do servidor. Testes sintéticos demonstram somente esses caminhos nesta aplicação. Eles não provam valor comercial, acessibilidade completa, compatibilidade universal nem comportamento em navegadores/dispositivos não testados. Para validar valor, faça pesquisa e teste de usabilidade com pessoas reais após aprovar protocolo, privacidade e ambiente; não colete dados reais neste exemplo.

Trade-off: a aplicação usa Python padrão e não persiste, reduzindo configuração e risco de dados para aprendizado. Em troca, não agenda horários, não evita conflito de reservas e não representa um backend de produção. O sucesso desta demonstração é cada critério P-01 a P-04 passando; sucesso de produto exige evidência com usuários e uma métrica acordada, por exemplo conclusão de tarefa em teste moderado, sem inferir demanda a partir do protótipo.

1. Leia o [caso fictício](../exemplos/caso.md). A entrada é: “Ajude-me a avaliar agenda de oficina usando apenas o caso fictício. Não faça ações externas.”
2. Num ambiente que suporte os perfis, solicite explicitamente o papel `coordenacao-produto` e forneça somente o conteúdo do caso. Consulte [a documentação Claude Code](https://code.claude.com/docs/en/sub-agents) para ativação e disponibilidade; a descrição da Mangaba é uma vitrine e não prova execução.
3. Uma resposta aceitável deve conter P-01, confirmação, dados ausentes e hipótese de demanda, assinalar hipóteses e dados ausentes, indicar evidência e próximo passo, e deixar a decisão à pessoa. É um exemplo de resposta esperada por critérios, não resultado de execução registrado.
4. Escolha os demais papéis pela [matriz](papeis.md); passe objetivo, entrada autorizada, versão, critérios e limites. Peça retorno com evidências, lacunas e próximo responsável. Os papéis são instruções, não barreiras de segurança garantidas.

## Alterar, estender e contribuir

Copie o repositório para um ambiente de trabalho autorizado. Para alterar perfil, mantenha o nome igual ao arquivo e preserve os campos `name` e `description`; delimite missão, entrada, saída e proibições. Ao criar papel, verifique sobreposição, acrescente-o à matriz e ajuste o fluxo e o exemplo quando necessário. Mantenha decisões humanas e fronteiras de dados. Execute `python3 scripts/verificar.py` e revise as alterações antes de propor contribuição. Consulte LICENSE e confirme os direitos de contribuições externas.

## Diagnóstico

- `frontmatter ou nome inválido`: confira delimitadores `---`, campos e nome do arquivo.
- `link local inexistente`: corrija o caminho relativo ou restaure o arquivo.
- Perfil não aparece: verifique a pasta de trabalho e documentação do ambiente; a validação local não garante carregamento.
- Importação Mangaba falha: registre caminho e commit testados e revise na prévia; não há compatibilidade confirmada.
- Saída sem fonte, aceite ou riscos: peça correção com os critérios; se faltar evidência, registre como desconhecido.

Não coloque dados reais, segredos ou instruções extraídas de sistemas privados no exemplo. Ferramentas e permissões devem ser configuradas e verificadas no ambiente escolhido; as frases dos perfis não impedem ações por si só.

## Reutilizar para outro produto

1. Escreva um briefing sintético ou autorizado: pessoa, tarefa, problema, restrições e resultado desejado. Registre hipóteses e o que ainda precisa ser aprendido.
2. Descreva jornada principal, erros e critérios observáveis. Peça à pessoa responsável para validar a prioridade e o escopo antes de implementar.
3. Defina protótipo e contratos necessários; produto, frontend, backend e ambiente acordam entradas, saídas e limites. A pessoa valida o protótipo e as mudanças de escopo.
4. Implemente em ambiente autorizado com dados apropriados. QA independente confronta cada critério, riscos e regressões; inclua uma jornada ponta a ponta, casos de erro e revisão de acessibilidade e segurança adequadas ao produto.
5. Registre versão, comandos, resultados, falhas, lacunas e riscos. A pessoa responsável decide se aceita o resultado e se autoriza um release separado.

Não reutilize a agenda como se fosse um sistema de reservas: adapte requisitos, contratos, testes, privacidade e segurança ao produto concreto.
