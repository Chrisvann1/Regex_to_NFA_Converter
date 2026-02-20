
EPSILON = ""

class NFANode:

    def __init__(self):

        self.isAccept = False 
        self.isStart = False
        #Keys = characters from nodes
        #values = List of nodes that activate the transition
        self.nodesConnected = {}

class NFA: 
    def __init__(self): 
        self.alphabet = []
        self.start = None
        self.accept = []

    #Builds a two state NFA for one character (start to accept)
    def setChar(self, char):
        #Initialize a start state for the NFA
        self.start = NFANode() 
        self.start.isStart = True 

        #Initialize an accept state for the NFA 
        accept_state = NFANode()
        accept_state.isAccept = True 
        self.accept = [accept_state]

        #Start state has a transition to an accept node
        #given a character
        self.start.nodesConnected[char] = [accept_state]


    #Used for the '.' character
    def setSigma(self):
        self.start = NFANode()
        self.start.isStart = True
        self.accept = [] 

        for c in self.alphabet:
            accept_state = NFANode()
            accept_state.isAccept = True
            self.start.nodesConnected[c] = [accept_state]
            self.accept.append(accept_state)


    #Used for two characters right beside eachother (concat)
    def concat(self, other):
        for accept_state in self.accept:
            accept_state.isAccept = False

            if EPSILON not in accept_state.nodesConnected:
                accept_state.nodesConnected[EPSILON] = []

            accept_state.nodesConnected[EPSILON].append(other.start)

        other.start.isStart = False
        self.accept = other.accept
        

    #Used for the '*' character
    def star(self): 
        start_accept = NFANode()
        start_accept.isStart = True 
        start_accept.isAccept = True 

        start_accept.nodesConnected[EPSILON] = [self.start] 
        for accept in self.accept: 
            if EPSILON not in accept.nodesConnected:
                accept.nodesConnected[EPSILON] = []
            accept.nodesConnected[EPSILON].append(self.start)

        self.start.isStart = False

        self.start = start_accept
        self.accept.append(start_accept)

    #Evaluate sequence
    def evalSeq(self, user_sequence, index = 0, current_nodes = None):
        #Uses a set to track multiple states and to avoid 
        #duplicates
        if current_nodes is None: 
            current_nodes = set([self.start]) 
        
        epsilon_reachable = set(current_nodes)
        stack = list(current_nodes)


        #Computes all epsilon closures to find the states 
        #a node can reach "for free"
        while stack: 
            node = stack.pop() 
            if EPSILON in node.nodesConnected: 
                for following_node in node.nodesConnected[EPSILON]:
                    if following_node not in epsilon_reachable: 
                        epsilon_reachable.add(following_node)
                        stack.append(following_node)


        #If end of sequence, check accept states
        if index == len(user_sequence): 
            for node in epsilon_reachable: 
                if node.isAccept:
                    return True 
            return False

        #Stores all reachable states for a given character
        char = user_sequence[index]
        next_nodes = set()
        for node in epsilon_reachable:
            if char in node.nodesConnected:
                for following_node in node.nodesConnected[char]:
                    next_nodes.add(following_node)

        #Returns false if the NFA can't go anywhere from 
        #a given node
        if not next_nodes:
            return False

        # Recurse using the next index
        return self.evalSeq(user_sequence, index + 1, next_nodes)