"""8x8 Othello/Reversi engine with Alpha-Beta Minimax and UCB1 MCTS."""

from __future__ import annotations

import math
import random
from typing import Any

DIRS = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
WEIGHTS = [
    [100, -20, 10, 5, 5, 10, -20, 100],
    [-20, -50, -2, -2, -2, -2, -50, -20],
    [10, -2, 5, 1, 1, 5, -2, 10],
    [5, -2, 1, 1, 1, 1, -2, 5],
    [5, -2, 1, 1, 1, 1, -2, 5],
    [10, -2, 5, 1, 1, 5, -2, 10],
    [-20, -50, -2, -2, -2, -2, -50, -20],
    [100, -20, 10, 5, 5, 10, -20, 100],
]


def opening_board() -> list[list[int]]:
    b = [[0] * 8 for _ in range(8)]
    b[3][3] = 2
    b[3][4] = 1
    b[4][3] = 1
    b[4][4] = 2
    return b


def get_flips(board: list[list[int]], r: int, c: int, player: int) -> list[tuple[int, int]]:
    if board[r][c] != 0:
        return []
    opp = 3 - player
    flips: list[tuple[int, int]] = []
    for dr, dc in DIRS:
        nr, nc = r + dr, c + dc
        line: list[tuple[int, int]] = []
        while 0 <= nr < 8 and 0 <= nc < 8 and board[nr][nc] == opp:
            line.append((nr, nc))
            nr += dr
            nc += dc
        if line and 0 <= nr < 8 and 0 <= nc < 8 and board[nr][nc] == player:
            flips.extend(line)
    return flips


def get_legal_moves(board: list[list[int]], player: int) -> list[list[int]]:
    moves: list[list[int]] = []
    for r in range(8):
        for c in range(8):
            if get_flips(board, r, c, player):
                moves.append([r, c])
    return moves


def apply_move(board: list[list[int]], r: int, c: int, player: int) -> list[list[int]]:
    nb = [row[:] for row in board]
    flips = get_flips(nb, r, c, player)
    nb[r][c] = player
    for fr, fc in flips:
        nb[fr][fc] = player
    return nb


def count_scores(board: list[list[int]]) -> dict[str, int]:
    black = sum(cell == 1 for row in board for cell in row)
    white = sum(cell == 2 for row in board for cell in row)
    return {"black": black, "white": white}


def _eval_board(board: list[list[int]], player: int) -> float:
    opp = 3 - player
    pos_score = 0.0
    for r in range(8):
        for c in range(8):
            if board[r][c] == player:
                pos_score += WEIGHTS[r][c]
            elif board[r][c] == opp:
                pos_score -= WEIGHTS[r][c]
    mob = len(get_legal_moves(board, player)) - len(get_legal_moves(board, opp))
    return pos_score + 5.0 * mob


def _alphabeta(
    board: list[list[int]],
    depth: int,
    alpha: float,
    beta: float,
    maximizing: bool,
    root_player: int,
) -> float:
    cur_player = root_player if maximizing else (3 - root_player)
    moves = get_legal_moves(board, cur_player)
    if depth == 0 or not moves:
        return _eval_board(board, root_player)

    if maximizing:
        val = -1e9
        for r, c in moves:
            nb = apply_move(board, r, c, cur_player)
            val = max(val, _alphabeta(nb, depth - 1, alpha, beta, False, root_player))
            alpha = max(alpha, val)
            if alpha >= beta:
                break
        return val
    val = 1e9
    for r, c in moves:
        nb = apply_move(board, r, c, cur_player)
        val = min(val, _alphabeta(nb, depth - 1, alpha, beta, True, root_player))
        beta = min(beta, val)
        if alpha >= beta:
            break
    return val


def _run_mcts(
    board: list[list[int]],
    player: int,
    iters: int,
    seed: int,
) -> tuple[list[int] | None, list[dict[str, Any]]]:
    rng = random.Random(seed)
    moves = get_legal_moves(board, player)
    if not moves:
        return None, []

    stats = {tuple(m): {"visits": 0, "wins": 0.0} for m in moves}
    for t in range(1, iters + 1):
        # UCB1 selection at root
        best_m = None
        best_ucb = -1e9
        for m in moves:
            st = stats[tuple(m)]
            if st["visits"] == 0:
                best_m = m
                break
            ucb = (st["wins"] / st["visits"]) + 1.41 * math.sqrt(math.log(t) / st["visits"])
            if ucb > best_ucb:
                best_ucb = ucb
                best_m = m

        assert best_m is not None
        sim_b = apply_move(board, best_m[0], best_m[1], player)
        cur_p = 3 - player
        for _ in range(16):
            ms = get_legal_moves(sim_b, cur_p)
            if not ms:
                cur_p = 3 - cur_p
                ms = get_legal_moves(sim_b, cur_p)
                if not ms:
                    break
            rm = rng.choice(ms)
            sim_b = apply_move(sim_b, rm[0], rm[1], cur_p)
            cur_p = 3 - cur_p

        sc = count_scores(sim_b)
        my_sc = sc["black"] if player == 1 else sc["white"]
        opp_sc = sc["white"] if player == 1 else sc["black"]
        win = 1.0 if my_sc > opp_sc else (0.5 if my_sc == opp_sc else 0.0)
        stats[tuple(best_m)]["visits"] += 1
        stats[tuple(best_m)]["wins"] += win

    candidates = [
        {
            "move": list(m),
            "visits": st["visits"],
            "win_rate": round(st["wins"] / max(1, st["visits"]), 3),
        }
        for m, st in stats.items()
    ]
    candidates.sort(key=lambda x: x["visits"], reverse=True)
    return candidates[0]["move"], candidates


def choose_ai_move(
    board: list[list[int]],
    player: int,
    engine: str = "alphabeta",
    depth_or_iters: int = 3,
    seed: int = 42,
) -> dict[str, Any]:
    """Choose best move using Alpha-Beta or MCTS."""
    moves = get_legal_moves(board, player)
    if not moves:
        return {
            "move": None,
            "new_board": board,
            "legal_moves": [],
            "candidates": [],
            "stats": count_scores(board),
        }

    if engine == "mcts":
        best_move, candidates = _run_mcts(board, player, max(10, depth_or_iters), seed)
    else:
        depth = max(1, min(4, depth_or_iters))
        candidates = []
        best_val = -1e9
        best_move = moves[0]
        for r, c in moves:
            nb = apply_move(board, r, c, player)
            val = _alphabeta(nb, depth - 1, -1e9, 1e9, False, player)
            candidates.append({"move": [r, c], "score": round(val, 2)})
            if val > best_val:
                best_val = val
                best_move = [r, c]
        candidates.sort(key=lambda x: x["score"], reverse=True)

    assert best_move is not None
    new_board = apply_move(board, best_move[0], best_move[1], player)
    next_moves = get_legal_moves(new_board, 3 - player)
    return {
        "move": best_move,
        "new_board": new_board,
        "legal_moves": next_moves,
        "candidates": candidates,
        "stats": count_scores(new_board),
    }


def _corner_fight_board() -> list[list[int]]:
    b = opening_board()
    b[0][1] = 2
    b[0][2] = 2
    b[0][3] = 1
    return b


PRESETS: dict[str, dict[str, Any]] = {
    "opening": {"title": "Standard Opening", "board": opening_board(), "player": 1},
    "corner_fight": {"title": "Corner Fight", "board": _corner_fight_board(), "player": 1},
}
