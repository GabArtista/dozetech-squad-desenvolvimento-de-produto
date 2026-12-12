# Fluxo e governança

| Etapa | Entrada → saída | Responsável e decisão |
|---|---|---|
| Descoberta | Objetivo, público, referências, prazo, orçamento e restrições → problema, hipóteses e perguntas | Coordenação; pessoa valida objetivo e prioridades |
| Jornadas | Requisitos iniciais → tarefas, estados, protótipo e acessibilidade | Design; pessoa aceita ou pede ajustes |
| Escopo | Protótipo aceito → requisitos identificados, critérios, dados e contratos de API | Produto, frontend e backend; pessoa aprova escopo |
| Construção | Contratos e ambiente autorizados → implementação e evidências | Frontend, backend e ambiente; segurança defensiva revisa riscos |
| Verificação | Requisitos e versão examinada → resultados, regressões, riscos e lacunas | QA independente; E2E nas jornadas críticas e revisão de segurança |
| Decisão | Evidência, riscos residuais e plano de reversão → recomendação | Pessoa decide release; implantação requer autorização separada |

Perguntas iniciais: quem usa e qual tarefa precisa concluir? Qual problema e resultado mensurável? Quais plataformas, exemplos e restrições? Quais dados e integrações são necessários e autorizados? Qual prazo, orçamento e responsável? O que caracteriza aceite e quais riscos são inaceitáveis?

Handoff mínimo: objetivo, versão, requisitos e critérios, entradas autorizadas, contrato, evidências, riscos, lacunas e próximo responsável. SEO e mobile entram somente quando pertinentes. Testes passam ou falham para uma versão e um ambiente; nunca demonstram ausência total de defeitos.
