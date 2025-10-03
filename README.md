# 🎮 Gerenciador de Sorteio de Campeões (LoL)

Um gerenciador de sorteio de campeões do League of Legends com registro de vitórias/derrotas, estatísticas e histórico completo de campeões jogados.

---

## 🔹 Funcionalidades

Este projeto permite:

- 🎲 **Sortear campeões** de uma lista (`champions.json`) ainda não usados.
- 🏆 **Registrar resultados** (vitória ou derrota) de cada sorteio.
- 📊 **Acompanhar estatísticas**: winrate, número de vitórias e derrotas, progresso de campeões jogados.
- 📋 **Ver histórico completo** de campeões jogados com data e resultado.

---

## 🖥️ Uso

Todos os comandos devem ser executados a partir da pasta `src` ou usando o alias configurado no PowerShell.

### Sorteio de campeão

Sorteia um campeão ainda não usado e pergunta se você venceu:

```bash
python -m src draw
```

Modo **verbose**, mostrando estatísticas após o sorteio:

```bash
python -m src draw -v
```

### Estatísticas

Mostra estatísticas gerais:

```bash
python -m src stats
```

Com a lista de campeões jogados:

```bash
python -m src stats -C
```

### Ver campeões vencidos ou perdidos

```bash
python -m src win    # 🏆 Campeões vencidos
python -m src lose   # ❌ Campeões perdidos
```

### Histórico completo

```bash
python -m src champions
```

### Remover último campeão registrado

```bash
python -m src undo       # Pergunta antes de remover
python -m src undo -s    # Remove sem confirmação
```

---

## 📂 Estrutura dos arquivos

| Arquivo | Descrição |
|---------|-----------|
| `config/champions.json` | Lista de campeões disponíveis para sorteio |
| `output/chosen.json`    | Histórico de campeões sorteados, com data e resultado |

### Exemplo de `chosen.json`

```json
[
  {
    "name": "Ahri",
    "won": true,
    "date": "02/10/2025"
  },
  {
    "name": "Darius",
    "won": false,
    "date": "02/10/2025"
  }
]
```

---

## ⚡ Dicas

- Para não precisar digitar `python -m src` sempre, configure um alias no PowerShell:

```powershell
function draw { python -m src @args }
```

- ✅ O programa **não repete campeões** que já foram sorteados.

---

## 📝 Licença

MIT License
