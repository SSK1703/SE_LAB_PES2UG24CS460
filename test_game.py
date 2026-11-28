from board import Board
from rules import valid_move, completed_boxes


def test_valid_horizontal_move():
    board = Board()

    assert valid_move(board, "H", 0, 0) is True


def test_valid_vertical_move():
    board = Board()

    assert valid_move(board, "V", 0, 0) is True


def test_repeated_move_is_invalid():
    board = Board()

    board.add_line("H", 0, 0)

    assert valid_move(board, "H", 0, 0) is False


def test_box_completion():
    board = Board()

    board.add_line("H", 0, 0)
    board.add_line("H", 1, 0)
    board.add_line("V", 0, 0)

    before = set(board.completed)

    board.add_line("V", 0, 1)

    completed = completed_boxes(
        board,
        before
    )

    assert completed == 1
    assert (0, 0) in board.completed


def test_game_end_condition():
    board = Board()

    for c in range(board.cols):
        board.horizontal[0][c] = True
        board.horizontal[1][c] = True
        board.horizontal[2][c] = True

    for r in range(board.rows):
        for c in range(board.cols + 1):
            board.vertical[r][c] = True

    board._recalculate_completed()

    assert board.is_complete() is True