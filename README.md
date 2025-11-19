# pyGameAIFoundation

Source code: [GitHub](https://github.com/KevinRGeurts/pyGameAIFoundation)
---
pyGameAIFoundation is a python package that provides classes for implementing decision making AI in games. It
includes classes for goal-oriented behavior, action execution, and blackboard architecture. A develper can use
these foundation classes to implement game goals and actions specific to their game, and to utilize
those objects to create goal-based behavior in a game.

## Credit where credit is due

- The package generally implements pseudo code from the book "Artificial Intelligence for Games",
  Second Edtion, by Ian Millington and John Funge, Chapter 5, 2009.

## Gob class

The Gob, which is an implementation of Goal-Oriented Behavior. Specifically, it implements
the Simple Selection mechanisim for choosing a game action from a set of goals and actions. It 
implements pseudo code from Section 5.7.2 of "Artificial Intelligence for Games".

## GameGoal class

GameGoal is an abstract base class. Concrete implementations of this class represent goals that
can be achieved in a game. It implements pseudo code from Section 5.7.2-3 of "Artificial Intelligence for Games".

A concrete implementation must implement the method ```getInsistence()```, which is called to get the
insistence (urgency or importance) value of the goal. The higher the insistence value, the more urgent or important the goal is.

## ActionManager class

The ActionManager class manages the scheduling and execution of actions in a game.
It implements pseudo code from Section 5.11.3 of "Artificial Intelligence for Games".

## GameAction class

GameAction is an abstract base class, GameAction. Concrete implementations of this class represent actions that
can be performed in a game. It generally implements pseudo code from Section 5.11.4 of "Artificial Intelligence for Games",
The possibility of actions being able to read and write data to a blackboard is additionally included, following the blackboard
architecture pattern described in Section 5.9 of the same book.

Concrete implementation child classes of GameAction must:
- Implement the method ```execute()```, which is called to enact the specific behavior of the action.
- Override the method ```isComplete()```, which is called to determine if the action is completed.
Concrete implementation child classes of GameAction also:
- May override the method ```canInterrupt()```, which is called to determine if this action can interrupt
  other actions, e.g., in the active collection of an ActionManager object.
- May override the method ```canDoBoth(...)```, which is called to determine of this action can be executed
  at the same time as another action, e.g., in the active collection of an ActionManager object.
- Should override the method ```getGoalChange(...)```, which is called to determine how this action affects
  the insistence of a specific goal, e.g., in the goal collection maintained by a Gob object.

### GameActionCombination class (child of GameAction)

The GameActonCombination class is a child of GameAction, and it represents a combination of game actions
that can be performed together (in parallel, at least in the sense of game logic).

### GameActionSequence class (child of GameAction)

The GameActionSequence class is a child of GameAction, and it represents a sequence of game actions that must be performed
in order in the sense of game logic.

## Usage

```python
# Local imports
from pyGameAIFoundation.gob import Gob
from pyGameAIFoundation.game_goal import GameGoal, GoalInsistence
from pyGameAIFoundation.action_manager import ActionManager
from pyGameAIFoundation.dummy_actions import dummyAction, dummyAction2


# Create a couple of concrete GameGoal subclasses with different insistence values.

class GoalOne(GameGoal):
    def getInsistence(self):
        """
        Return the insistence value of the goal.
        :return: The insistence value of the goal, int
        """
        return GoalInsistence.LOW


class GoalTwo(GameGoal):
    def getInsistence(self):
        """
        Return the insistence value of the goal.
        :return: The insistence value of the goal, int
        """
        return GoalInsistence.MEDIUM

        
# Create the Gob (goal-oriented behavior) object. 
gob = Gob()

# Add goals to the Gob.
gob.add_goal(GoalOne('Lower insistence value goal'))
gob.add_goal(GoalTwo('Higher insistence value goal'))

# Create actions and add them to the Gob.
gob.add_action(dummyAction(priority=4))
gob.add_action(dummyAction2(priority=2))
    
# Create the ActionManager.
mgr = ActionManager()

# Choose the top goal to achieve and the best action to execute to achieve it.
(bestAct, topGoal) = gob.chooseAction()
  # Set the expiry time for the action.
bestAct.expiry_time = mgr.currentTime + bestAct.expiry_time
print(f'Chose action with priority {bestAct.priority} to fulfill goal "{topGoal.name}" with insistence {topGoal.getInsistence()}')

# Schedule the best action in the ActionManager.
mgr.scheduleAction(bestAct)

# Output the action manager state.
print(f'Action Manager State before execution:\n{mgr}')

# Execute the action manager.
mgr.execute()

# Output the action manager state.
print(f'Action Manager State after execution:\n{mgr}')
```

## Demonstration

To run the Demo Application, type ```python -m pyGameAIFoundation.main``` in a terminal window. Note, that this assumes that the
pyGameAIFoundation package has been installed in your Python environment.

## Unittests

Unittests for the pyGameAIFoundation are in the tests directory, with filenames starting with test_. To run the unittests,
type ```python -m unittest discover -s ..\..\tests -v``` in a terminal window in the src\pyGameAIFoundation directory.

## License
MIT License. See the LICENSE file for details
