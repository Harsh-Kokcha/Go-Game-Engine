from game.go import Board
import random
import time


class Agent1:
    def __init__(self,color,rollout_limit=1000 ,time_limit=20.0):
        #:param color: black or white
        self.color = color.upper()
        self.rollout_limit= rollout_limit
        self.time_limit =time_limit

    def __str__(self):
        return f"<Agent1(Group2 agent) {self.color}>"
    
    def simulate(self,board:Board,action):
        
        temp_board = board.copy()
        temp_board.put_stone(action,check_legal=False)

        while temp_board.winner is None:
            actions =temp_board.get_legal_actions()
            if not actions:
                break
            action=random.choice(actions)
            temp_board.put_stone(action,check_legal=False)

        return temp_board.winner
    
    def get_action(self,board:Board):
        actions = board.get_legal_actions()
        if not actions:
            return None

        results = {a: 0 for a in actions}
        plays = {a: 0 for a in actions}

        start_time =time.time()

        while time.time()- start_time < self.time_limit:
            action = random.choice(actions)
            winner= self.simulate(board, action)
            plays[action]+=1
            if winner== self.color:
                results[action]+=1

        best_move = max(actions,key= lambda a:results[a]/plays[a] if plays[a]>0 else -1)
        return best_move