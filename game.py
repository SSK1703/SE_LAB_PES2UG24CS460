from board import Board
from rules import valid_move, completed_boxes


class DotsAndBoxes:
    def __init__(self):
        self.board = Board()
        self.current = 0
        self.scores = [0, 0]
        self.history = []

    def undo(self):
        if not self.history:
            print("Nothing to undo.")
            return False

        move = self.history.pop()

        orientation, row, col, previous_player, score_change = move

        self.board.remove_line(orientation, row, col)

        self.scores[previous_player] -= score_change

        self.current = previous_player

        print("Last move has been undone.")
        return True

    def run(self):
        print("Dots and Boxes")
        print("Enter moves as H row col or V row col.")
        print("Rows and columns start at 0.")
        print("Type UNDO to undo the previous move.")
        print("Example: H 0 1")

        while not self.board.is_complete():

            self.board.display(self.scores, self.current)

            raw = input(
                f"Player {self.current + 1}, move: "
            ).strip().upper()

            # -----------------------------
            # UNDO FEATURE
            # -----------------------------
            if raw == "UNDO":
                self.undo()
                continue

            parts = raw.split()

            # -----------------------------
            # INPUT VALIDATION
            # -----------------------------
            if len(parts) != 3:
                print("Invalid format.")
                print("Use H row col or V row col.")
                continue

            orientation, row, col = parts

            if orientation not in {"H", "V"}:
                print("Orientation must be H or V.")
                continue

            if not row.isdigit() or not col.isdigit():
                print("Row and column must be numbers.")
                continue

            row, col = int(row), int(col)

            # -----------------------------
            # MOVE VALIDATION
            # -----------------------------
            if not valid_move(
                self.board,
                orientation,
                row,
                col
            ):
                print("Invalid or already-used move.")
                continue

            # Store state before move
            before = set(self.board.completed)

            player_before = self.current

            # Make move
            self.board.add_line(
                orientation,
                row,
                col
            )

            newly_completed = completed_boxes(
                self.board,
                before
            )

            # -----------------------------
            # SCORE + TURN HANDLING
            # -----------------------------
            self.scores[self.current] += newly_completed

            # Save move for UNDO
            self.history.append(
                (
                    orientation,
                    row,
                    col,
                    player_before,
                    newly_completed
                )
            )

            if newly_completed:
                print(
                    f"Player {self.current + 1} "
                    f"completed {newly_completed} "
                    f"box(es) and plays again."
                )
            else:
                self.current = 1 - self.current

        # -----------------------------
        # GAME OVER
        # -----------------------------
        self.board.display(
            self.scores,
            self.current
        )

        print("Game over!")

        if self.scores[0] == self.scores[1]:
            print("The game is a draw.")
        else:
            winner = (
                1
                if self.scores[0] > self.scores[1]
                else 2
            )

            print(f"Player {winner} wins!")