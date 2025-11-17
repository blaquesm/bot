from aiogram.fsm.state import State, StatesGroup

class SurveyStates(StatesGroup):
    q0_name = State()
    q1_experience = State()
    q2_restrictions = State()
    q3_goals = State()
    q4_schedule = State()
    q5_wishes = State()