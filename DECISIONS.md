## Project Decisions

## Team

Team 01

## Individual repositories

- Student Ron Robert-Lina: https://github.com/ronsports/geometry-game-team-01
- Student Kasar Vellend: https://github.com/kasparinjo/geometry-game
- Student Kevin Mandel: https://github.com/Mandela15e/geomerty-game 

## Selected base project

-Student Ron Robert-Lina 
https://github.com/ronsports/geometry-game-team-01

## Reasons for selecting the base project

Pakus välja kasutame tema oma main repona kellegil ei olnud head põhjust miks mitte tema oma valida.

## Solutions reused from the other project
Pythoni

## Mission 02 \u2013 Architecture decisions

### Decision 1 \u2013 Inheritance
Decision:
`GraphicalPoint` inherits from `Point` and `GraphicalRectangle` inherits from `Rectangle`.

Reason:
It allows us to reuse existing geometry logic (`distance`, `falls_in_rectangle`, `area`) without duplicating code. It keeps future development clean and maintainable.

### Decision 2 \u2013 Shared Turtle object
Decision:
All graphical objects receive the existing Turtle object (`pen`) as a method parameter.

Reason:
This allows all graphical components to use the same drawing environment and makes automated testing possible with mock objects without creating a graphical window.

### Decision 3 \u2013 Common drawing interface
Decision:
All drawable classes implement a `draw(pen)` method.

Reason:
Provides a consistent interface (polymorphism) so `game_ui.py` can render any graphical object the same way, making it easier to add new shapes in the future.

### Decision 4 \u2013 Coordinate system
Decision:
The Turtle screen uses `setworldcoordinates` scaled to fit the 0\u201320 coordinate grid.

Reason:
Makes mathematical coordinates match the visual screen directly, simplifying rectangle and point positioning.

### Decision 5 \u2013 Separation of geometry and graphics
Decision:
`geometry.py` contains zero Turtle imports; graphics and color rules are handled separately.

Reason:
Allows the core geometry logic to be reused in other applications and easily unit tested independently of the UI.

### Decision 6 \u2013 Continuous Integration
Decision:
GitHub Actions automatically runs syntax checks and unit tests on every push and pull request.

Reason:
Catches bugs early and ensures that the `main` branch always remains functional and passing tests.

