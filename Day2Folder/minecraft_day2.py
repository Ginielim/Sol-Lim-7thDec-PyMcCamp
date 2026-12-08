# AT THE END OF LESSON, COPY YOUR CODE FROM MINECRAFT HERE.
# THIS IS SO THAT YOU HAVE A RECORD OF YOUR CODE FROM MINECRAFT CODE BUILDER
def on_on_chat():
    agent.teleport_to_player()

def Forward(steps):
   agent.move(FORWARD, steps)


def Back(steps):
   agent.move(BACK, steps)

def Up(steps):
   agent.move(UP, steps)
   
def Down(steps):
   agent.move(DOWN, steps)
   
def turnleft():
   agent.turn(LEFT)

def turnright():
   agent.turn(RIGHT)

def MoveSteps():
    agent.move(FORWARD, 4)
    agent.turn(LEFT)
    agent.move(FORWARD, 4)
    agent.turn(RIGHT)
    agent.move(FORWARD, 3)
    agent.move(UP, 1)
    agent.move(FORWARD, 1)
    agent.move(UP, 1)
    agent.move(FORWARD, 1)
    agent.move(UP, 1)
    agent.move(FORWARD, 3)
    agent.move(DOWN, 1)
    agent.move(FORWARD, 1)
    agent.move(DOWN, 1)
    agent.move(FORWARD, 1)
    agent.move(DOWN, 1)
    
def choppingTree(height):
    for i in range (height):
        agent.destroy(FORWARD)
        agent.move(UP, 1)
    agent.move(DOWN,height)
    agent.collect_all()

def mineore(length):
    for i in range (length):
        agent.destroy(FORWARD)
        agent.destroy(LEFT)
        agent.destroy(RIGHT)
        agent.destroy(DOWN)
        agent.collect_all()
        agent.move(FORWARD, 1)





player.on_chat("come", on_on_chat)
player.on_chat("fw", Forward)
player.on_chat("bk", Back)
player.on_chat("up", Up)
player.on_chat("dn",Down)
player.on_chat("lt", turnleft)
player.on_chat("rh", turnright)
player.on_chat("move", MoveSteps)
player.on_chat("chop", choppingTree)
player.on_chat("mine", mineore)
