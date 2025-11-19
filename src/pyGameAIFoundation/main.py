"""
This module provides a simple console application demonstration of the pyGameAIFoundation package.

__main__
(1) Creates a Gob (goal-oriented behavior) object, and adds two goals with different insistence values.
(2) Then adds two dummy actions with different priorities to the Gob.
(3) Then asks the Gob to choose the best action to fulfill the most insistent goal, and schedules that
    action in an ActionManager.
(4) Finally, it executes the ActionManager and outputs the state before and after execution.

Exported Classes:
    GoalOne - A goal class with an insistence value of 2.
    GoalTwo - A goal class with an insistence value of 4.

Exported Exceptions:
    None
 
Exported Functions:
    None
"""


# Standard


# Local
from pyGameAIFoundation.gob import Gob
from pyGameAIFoundation.game_goal import GameGoal, GoalInsistence
from pyGameAIFoundation.action_manager import ActionManager
from pyGameAIFoundation.dummy_actions import dummyAction, dummyAction2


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

# TODO: Create a pair of GameAction subclasses with different implementations of getGoalChange(...)


if __name__ == '__main__':
    
    """
    Query the user for how they wish to demonstrate pyGameAIFoundation package.
    """
    
    print('----------------------------------------')
    print('*** pyGameAIFoundation Demonstration ***')
    print('----------------------------------------')
        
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

    # Choose the best action to execute.
    (bestAct, topGoal) = gob.chooseAction()
    bestAct.expiry_time = mgr.currentTime + bestAct.expiry_time  # Set the expiry time for the action.
    print(f'Chose action with priority {bestAct.priority} to fulfill goal "{topGoal.name}" with insistence {topGoal.getInsistence()}')

    # Schedule the best action in the ActionManager.
    mgr.scheduleAction(bestAct)

    # Output the action manager state.
    print(f'Action Manager State before execution:\n{mgr}')

    # Execute the action manager.
    mgr.execute()

    # Output the action manager state.
    print(f'Action Manager State after execution:\n{mgr}')

    # TODO: Create a GameActionSequence and demonstrate its use in the Gob and ActionManager, including
    # use of the blackboard.

    # TODO: Create a GameActionCombination and demonstrate its use in the Gob and ActionManager.
