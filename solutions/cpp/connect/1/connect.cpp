#include "connect.h"

#include <set>
#include <utility>

namespace connect {
namespace {

bool connected(const std::vector<std::string>& grid, char player) {
    const int rows = static_cast<int>(grid.size());
    if (rows == 0) return false;
    const int cols = static_cast<int>(grid[0].size());

    std::vector<std::pair<int, int>> stack;
    std::set<std::pair<int, int>> seen;

    auto visit = [&](int r, int c) {
        if (r >= 0 && r < rows && c >= 0 &&
            c < static_cast<int>(grid[r].size()) &&
            grid[r][c] == player && seen.insert({r, c}).second) {
            stack.push_back({r, c});
        }
    };

    // O starts on the top edge, X on the left edge.
    if (player == 'O') {
        for (int c = 0; c < cols; ++c) visit(0, c);
    } else {
        for (int r = 0; r < rows; ++r) visit(r, 0);
    }

    while (!stack.empty()) {
        const auto [r, c] = stack.back();
        stack.pop_back();

        if (player == 'O' && r == rows - 1) return true;
        if (player == 'X' && c == cols - 1) return true;

        visit(r, c - 1);
        visit(r, c + 1);
        visit(r - 1, c);
        visit(r - 1, c + 1);
        visit(r + 1, c - 1);
        visit(r + 1, c);
    }
    return false;
}

}  // namespace

std::string winner(const std::vector<std::string>& board) {
    std::vector<std::string> grid;

    for (const auto& line : board) {
        std::string row;
        for (char ch : line) {
            if (ch != ' ') row += ch;
        }
        grid.push_back(row);
    }

    if (connected(grid, 'X')) return "X";
    if (connected(grid, 'O')) return "O";
    return "";
}

}  // namespace connect