## Development Team

| Name | GitHub username |
|------|-----------------|
| Ron Robert-Lina | ronsports |
| Kasar Vellend | kasparinjo |
| Kevin Mandel | Mandela15e |

## Development Workflow

1. Create a GitHub Issue.
2. Assign a developer.
3. Create a feature branch.
4. Implement the functionality.
5. Test the changes.
6. Create a Pull Request.
7. Perform Code Review.
8. Verify CI results.
9. Merge into main.

## Object-oriented programming

### Inheritance
`GraphicalPoint` inherits from `Point` (in `graphical_point.py`) and `GraphicalRectangle` inherits from `Rectangle` (in `graphical_rectangle.py`). This reuses existing coordinate storage and geometry calculations (like `distance()` and `falls_in_rectangle()`) using `super().__init__()`, without rewriting the math.

### Polymorphism
Both `GraphicalPoint` and `GraphicalRectangle` implement a common `draw(pen)` method. This allows the UI (`game_ui.py`) to draw different graphical objects using the exact same method call, without needing to know their internal drawing logic.

### Composition
`RectangleGameUI` in `game_ui.py` is composed of other objects: it creates and manages the Turtle screen/pen, the coordinate grid, the `GraphicalRectangle`, and a list of `GraphicalPoint` objects to display the complete game window.

### Separation of Concerns
The core geometry logic (`geometry.py`) is strictly separated from the Turtle visualization (`graphical_point.py`, `graphical_rectangle.py`, `grid.py`) and the user interface (`game_ui.py`). For example, `GraphicalPoint.draw()` only handles drawing the dot, while `game_ui.py` decides whether the point should be green or red based on `falls_in_rectangle()`.

## Application preview

![Geometry Game](docs/images/geometry-game-mission-02.png)

## Development Team

| Name | GitHub username | Responsibility |
|------|-----------------|----------------|
| Ron Robert-Lina | ronsports | Cordinate grid |
| Kasar Vellend | kasparinjo | GraphicalRectangle |
| Kevin Mandel | Mandela15e | GraphicalPoint |
