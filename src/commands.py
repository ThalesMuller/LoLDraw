from .storage import save_chosen
from .utils import today
import random


GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"


def draw(champ_list, chosen, verbose=False):
    already_chosen_names = [c["name"] for c in chosen]
    remaining = [c for c in champ_list if c not in already_chosen_names]

    if not remaining:
        print("Todos os campeões foram usados!")
        return

    if verbose:
        stats(champ_list, chosen)

    winner = random.choice(remaining)
    print(f"🎲 Sorteado: {YELLOW}{winner}{RESET}\n")

    while True:
        result = input("Você venceu com esse campeão? (s/n): ").strip().lower()
        if result in ["s", "n"]:
            break
        print("Digite apenas 's' para sim ou 'n' para não.")

    won = (result == "s")
    chosen.append({"name": winner, "won": won, "date": today()})
    save_chosen(chosen)

    print(f"\nResultado salvo: {winner} - {'🏆 Vitória' if won else '❌ Derrota'} em {today()}")

    if verbose:
        stats(champ_list, chosen)


def stats(champ_list, chosen, show_champions=False):
    total_champs = len(champ_list)
    played = len(chosen)
    wins = sum(1 for c in chosen if c["won"])
    losses = played - wins
    winrate = (wins / played * 100) if played > 0 else 0
    progress = (played / total_champs * 100) if total_champs > 0 else 0

    print("📊 Estatísticas Gerais\n")
    print(f"🏆 Vitórias: {GREEN}{wins}{RESET}")
    print(f"❌ Derrotas: {RED}{losses}{RESET}")
    print(f"🎯 Winrate: {YELLOW}{winrate:.2f}%{RESET}")
    print(f"🗂  Campeões jogados: {played}/{total_champs} ({progress:.2f}%)\n")

    if show_champions:
        champions(champ_list, chosen)

def win(champ_list, chosen):
    wins = [c for c in chosen if c["won"]]
    print("🏆 Campeões Vencidos\n")
    if wins:
        for c in wins:
            print(f"{GREEN}✅ {c['name']} ({c['date']}){RESET}")
    else:
        print("Nenhum campeão ainda.\n")
    print()

def lose(champ_list, chosen):
    losses = [c for c in chosen if not c["won"]]
    print("❌ Campeões Perdidos\n")
    if losses:
        for c in losses:
            print(f"{RED}❌ {c['name']} ({c['date']}){RESET}")
    else:
        print("Nenhum campeão ainda.\n")
    print()


def champions(champ_list, chosen):
    print("📋 Todos os Campeões Jogados\n")
    if chosen:
        for c in chosen:
            status_icon = "✅" if c["won"] else "❌"
            color = GREEN if c["won"] else RED
            print(f"{color}{status_icon} {c['name']} - {c['date']}{RESET}")
    else:
        print("Nenhum campeão ainda.\n")
    print()

def undo(champ_list, chosen, skip_confirm=False):
    if not chosen:
        print("⚠️ Nenhum campeão registrado ainda.")
        return

    last = chosen[-1]
    if not skip_confirm:
        while True:
            confirm = input(f"Tem certeza que deseja remover {last['name']}? (s/n): ").strip().lower()
            if confirm in ["s", "n"]:
                break
            print("Digite apenas 's' para sim ou 'n' para não.")
        if confirm == "n":
            print("Ação cancelada.")
            return

    removed = chosen.pop()
    save_chosen(chosen)
    result_icon = "✅" if removed["won"] else "❌"
    color = GREEN if removed["won"] else RED
    print(f"\n↩️ Último campeão removido: {color}{result_icon} {removed['name']} - {removed['date']}{RESET}\n")
