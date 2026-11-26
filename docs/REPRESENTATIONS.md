# Tabela de representações: conceito / consola / modelo / mockup

Exemplo usado (mockup `docs/mockup.png`): peão do jogador 1 na casa 12, peão do jogador 2 na casa 16, vez do jogador 2.

| Conceito do jogo | Consola | Modelo (Java) | Mockup |
| --- | --- | --- | --- |
| Estado dos dois peões | `Posições (12, 16)` | `game.positions()` devolve `"(12, 16)"` | Peão azul «1» na casa 12 e laranja «2» na casa 16; texto «Posições (12, 16)» na barra inferior |
| Peão do jogador 1 | `1` ao lado do número da casa, ex. `[12 1 ]` | `Player` com `getPosition() == 12` | Círculo azul com «1» |
| Casa normal | `[13   ]` | `NormalCell` (`hasEffect() == false`) | Quadrado bege |
| Casa de avanço | `[ 3+  ]` | `AdvanceCell(3, 8, "Eléctrico 22")` | Quadrado verde, ▲ e «avança → 8» |
| Casa de recuo | `[14-  ]` | `ReturnCell(14, 10, "Nevoeiro")` | Quadrado vermelho, ▼ e «recua → 10» |
| Efeitos encadeados | `Efeito! ...` (uma linha por efeito) | ciclo em `Game.playTurn` (máx. `MAX_CHAIN`) | Setas verdes/vermelhas sucessivas (9 → 14 → 10 → 15) |
| Meta | `[30   ]` e «chegou à meta e venceu!» | `position >= board.size()`, `isFinished()`, `getWinner()` | Casa dourada «META» |
| Dado | `Dado aleatório: 4` ou número escrito | `DiceSource` (`RandomDice`) ou `InputParser.parseRoll` e depois `playTurn(int)` | Botões «Lançar dado» e «Dado manual» |
| Vez e ronda | `Ronda 5/30`, «Jogador 2, ...» | `currentPlayer()`, `getRound()` | Barra «Vez: Jogador 2 · Dado: 4 · Ronda 5/30» |
| Entrada inválida | «Entrada inválida: usa um número de 1 a 6.» | `parseRoll` devolve vazio; `playTurn` não é chamado e o estado não muda | (mensagem de erro no ecrã final) |
| Quitar / recomeçar | `q` / `r` | `Game.restart()` | (botões no ecrã final) |
