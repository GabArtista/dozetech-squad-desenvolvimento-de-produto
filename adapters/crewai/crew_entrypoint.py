"""Runner opcional CrewAI. --plan é local; --run requer configuração e aceite explícito."""
import argparse
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ORDER = ('coordenacao_produto_task', 'design_jornadas_task', 'backend_api_task', 'frontend_task', 'mobile_task', 'seo_web_task', 'ambiente_linux_task', 'seguranca_defensiva_task', 'qa_independente_task')


def load_config():
    try:
        import yaml
    except ImportError as exc:
        raise SystemExit("Instale PyYAML no ambiente autorizado.") from exc
    agents = yaml.safe_load((ROOT / "config/agents.yaml").read_text(encoding="utf-8"))
    tasks = yaml.safe_load((ROOT / "config/tasks.yaml").read_text(encoding="utf-8"))
    return agents, tasks


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--plan", action="store_true", help="confere contagens localmente, sem CrewAI/provedor")
    modes.add_argument("--run", action="store_true", help="executa após revisão e confirmação explícita")
    parser.add_argument("--model", help="identificador do modelo configurado no CrewAI")
    args = parser.parse_args(argv)
    if args.run and not args.model:
        parser.error("--run exige --model escolhido explicitamente")
    if args.plan and args.model:
        parser.error("--model só pode ser usado com --run")
    agents_cfg, tasks_cfg = load_config()
    if set(ORDER) != set(tasks_cfg) or any(row.get("agent") not in agents_cfg for row in tasks_cfg.values()):
        parser.error("Ordem ou agentes incompatíveis com o YAML")
    if args.plan:
        print("Ordem: " + " → ".join(ORDER))
        print(f"Plano local: {len(agents_cfg)} agentes; {len(tasks_cfg)} tarefas; nenhum provedor chamado.")
        return 0
    print("--run pode transmitir o briefing sintético ao provedor configurado e gerar custos.")
    if input("Digite EXECUTAR CREW AUTORIZADA para continuar: ").strip() != "EXECUTAR CREW AUTORIZADA":
        print("Execução cancelada.")
        return 2
    os.environ["OTEL_SDK_DISABLED"] = "true"
    os.environ["CREWAI_DISABLE_TELEMETRY"] = "true"
    try:
        from crewai import Agent, Crew, LLM, Process, Task
    except ImportError as exc:
        raise SystemExit("CrewAI não está instalado neste ambiente autorizado.") from exc
    llm = LLM(model=args.model)
    agents = {
        key: Agent(config=row, llm=llm, tools=[], allow_delegation=False,
                   allow_code_execution=False)
        for key, row in agents_cfg.items()
    }
    tasks = [
        Task(config={k: v for k, v in row.items() if k != "agent"}, agent=agents[row["agent"]])
        for row in (tasks_cfg[key] for key in ORDER)
    ]
    crew = Crew(agents=list(agents.values()), tasks=tasks,
                process=Process.sequential, verbose=False)
    briefing = (ROOT / "fixtures/briefing.txt").read_text(encoding="utf-8")
    print(crew.kickoff(inputs={"briefing": briefing}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
