# AT THE END OF LESSON, COPY YOUR CODE FROM MINECRAFT HERE.
# THIS IS SO THAT YOU HAVE A RECORD OF YOUR CODE FROM MINECRAFT CODE BUILDER
def Teleport():
    agent.teleport_to_player()

player.on_chat("come", Teleport)



agent.move(UP,1)
agent.move(DOWN,1)

#turn commands
agent.turn(LEFT)
agent.turn(RIGHT)

def Forward(steps):
    agent.move(FORWARD,steps)

player.on_chat("fw",Forward)

def Back(steps):
    agent.move(BACK,steps)
    
player.on_chat("bk", Back)

def Up(steps):
    agent.move(UP,steps)

player.on_chat("up",Up)

def Down(steps):
    agent.move(DOWN,steps)

player.on_chat("dn",Down)

def turn_left():
    agent.turn(LEFT)

player.on_chat("tl", turn_left)


def turn_right():
    agent.turn(RIGHT)

player.on_chat("tr", turn_right)


def MoveSteps():
    agent.move(FORWARD,5)
    agent.move(LEFT,5)
    agent.move(FORWARD,5)
    agent.move(UP, 1)
    agent.move(FORWARD,1)
    agent.move(UP, 1)
    agent.move(FORWARD, 1)
    agent.move(UP, 1)
    agent.move(FORWARD, 1)
    agent.move(FORWARD, 1)
    def Teleport():
        agent.teleport_to_player()

    player.on_chat("come", Teleport)



    agent.move(UP,1)
    agent.move(DOWN,1)

    #turn commands
    agent.turn(LEFT)
    agent.turn(RIGHT)

    def Forward(steps):
        agent.move(FORWARD,steps)

    player.on_chat("fw",Forward)

    def Back(steps):
        agent.move(BACK,steps)
        
    player.on_chat("bk", Back)

    def Up(steps):
        agent.move(UP,steps)

    player.on_chat("up",Up)

    def Down(steps):
        agent.move(DOWN,steps)

    player.on_chat("dn",Down)

    def turn_left():
        agent.turn(LEFT)

    player.on_chat("tl", turn_left)


    def turn_right():
        agent.turn(RIGHT)

    player.on_chat("tr", turn_right)


    def MoveSteps():
        agent.move(FORWARD,5)
        agent.move(LEFT,5)
        agent.move(FORWARD,5)
        agent.move(UP, 1)
        agent.move(FORWARD,1)
        agent.move(UP, 1)
        agent.move(FORWARD, 1)
        agent.move(UP, 1)
        agent.move(FORWARD, 1)
        agent.move(FORWARD, 1)
        agent.move(DOWN, 1)
        def Teleport():
            agent.teleport_to_player()

        player.on_chat("come", Teleport)



        agent.move(UP,1)
        agent.move(DOWN,1)

        #turn commands
        agent.turn(LEFT)
        agent.turn(RIGHT)

        def Forward(steps):
            agent.move(FORWARD,steps)

        player.on_chat("fw",Forward)

        def Back(steps):
            agent.move(BACK,steps)
            
        player.on_chat("bk", Back)

        def Up(steps):
            agent.move(UP,steps)

        player.on_chat("up",Up)

        def Down(steps):
            agent.move(DOWN,steps)

        player.on_chat("dn",Down)

        def turn_left():
            agent.turn(LEFT)

        player.on_chat("tl", turn_left)


        def turn_right():
            agent.turn(RIGHT)

        player.on_chat("tr", turn_right)


        def MoveSteps():
            agent.move(FORWARD,5)
            agent.move(LEFT,5)
            agent.move(FORWARD,5)
            agent.move(UP, 1)
            agent.move(FORWARD,1)
            agent.move(UP, 1)
            agent.move(FORWARD, 1)
            agent.move(UP, 1)
            agent.move(FORWARD, 1)
            agent.move(DOWN, 1)
            agent.move(FORWARD, 1)
            agent.move(DOWN,1)

        player.on_chat("flf", MoveSteps)

        agent.move(DOWN,1)

    player.on_chat("flf", MoveSteps)

    agent.move(FORWARD, 1)
    agent.move(DOWN,1)

player.on_chat("flf", MoveSteps)



def choppingTree(height):
    for i in range(height):
        agent.destroy(FORWARD)
        agent.move(UP,1)
    agent.move(DOWN,height)
    agent.collect_all()

player.on_chat("chop", choppingTree)



def mineore(length):
    for i in range(length):
        agent.destroy(FORWARD)
        agent.destroy(LEFT)
        agent.destroy(RIGHT)
        agent.destroy(DOWN)
        agent.collect_all()
        agent.move(FORWARD,1)

player.on_chat("mine", mineore)



def buildwall(height):
    for i in range(height):
        agent.place(FORWARD)
        agent.move(UP,1)


    agent.move(DOWN, height) # come back Down
    agent.move(RIGHT,1)      # ready for next column

player.on_chat("wall", buildwall)