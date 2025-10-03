import argparse
from .storage import load_champions, load_chosen
from . import commands

# Dicionário de comandos e funções
COMMANDS = {
    "draw": commands.draw,
    "d": commands.draw,
    "stats": commands.stats,
    "s": commands.stats,
    "win": commands.win,
    "w": commands.win,
    "lose": commands.lose,
    "l": commands.lose,
    "champions": commands.champions,
    "c": commands.champions,
    "undo": commands.undo,
    "u": commands.undo
}

def main():
    parser = argparse.ArgumentParser(
        prog="draw.py",
        description="📊 Gerenciador de Sorteio de Campeões\n"
                    "Sortear campeões, registrar vitória/derrota e acompanhar estatísticas."
    )

    subparsers = parser.add_subparsers(
        title="Comandos disponíveis",
        description="Escolha um comando para executar",
        dest="command",
        required=True
    )

    # Draw
    draw_parser = subparsers.add_parser(
        "draw",
        help="🎲 Sorteia um campeão e registra vitória/derrota",
        aliases=["d"],
        description="Sorteia um campeão ainda não usado e pergunta se você venceu.\n"
                    "Opções:\n"
                    "  -v, --verbose  Mostra estatísticas após o sorteio"
    )
    draw_parser.add_argument("-v", "--verbose", action="store_true", help="Mostra estatísticas após o sorteio")

    # Stats
    stats_parser = subparsers.add_parser(
        "stats",
        help="📈 Mostra estatísticas gerais",
        aliases=["s"],
        description="Mostra vitórias, derrotas, winrate e progresso.\n"
                    "Opções:\n"
                    "  -C, --champions  Mostra também a lista de campeões jogados"
    )
    stats_parser.add_argument("-C", "--champions", action="store_true", help="Mostra também a lista de campeões jogados")

    # Win
    subparsers.add_parser("win", help="🏆 Mostra os campeões que você venceu", aliases=["w"])
    # Lose
    subparsers.add_parser("lose", help="❌ Mostra os campeões que você perdeu", aliases=["l"])
    # Champions
    subparsers.add_parser("champions", help="📋 Mostra todos os campeões jogados com data e W/L", aliases=["c"])
    # Undo
    undo_parser = subparsers.add_parser(
        "undo",
        help="↩️ Remove o último campeão registrado",
        aliases=["u"],
        description="Remove o último campeão registrado do histórico.\n"
                    "Opções:\n"
                    "  -s, --skip-confirm  Ignora a pergunta de confirmação"
    )
    undo_parser.add_argument("-s", "--skip-confirm", action="store_true", help="Ignora a pergunta de confirmação")

    args = parser.parse_args()

    champ_list = load_champions()
    chosen = load_chosen()

    # Executa o comando passando os argumentos necessários
    func = COMMANDS[args.command]

    # Draw precisa do verbose
    if args.command in ["draw", "d"]:
        func(champ_list, chosen, verbose=args.verbose)
    # Stats precisa do -C
    elif args.command in ["stats", "s"]:
        func(champ_list, chosen, show_champions=args.champions)
    # Undo precisa do skip-confirm
    elif args.command in ["undo", "u"]:
        func(champ_list, chosen, skip_confirm=args.skip_confirm)
    else:
        func(champ_list, chosen)

if __name__ == "__main__":
    main()
