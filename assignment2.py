# =============================== START OF QUESTION 1 ================================
from collections import deque

class Vertex:
    """
    A generic Vertex class that represents a node in the flow network and the residual network. In the context of the assignment, the nodes will
    represent students, the student intermediary nodes, time slots, classrooms, max pool node and the source and sink nodes.
    The intermediary for students are used to connect students to non-preferred time slots, making it a less optimal path. On the other hand, the
    the max pool node is used to constrict the flow in the network so that the sink can only take in an equivalent amount of flow to the number of students.
    """
    def __init__(self, id):
        """
        Function Description:
            Initializes a vertex object with an id, empty edges list, discovered, visited, previous, and time_slot_id attribute.
          
        Input:
            id: an integer, the id of the vertex
        
        Returns:
            None, initializes the vertex object
        
        Time Complexity: O(1)
            No loops, we are simply initializing primitive values and an empty list, time complexity of O(1).
        
        Aux Space Complexity: O(1)
            Only additional constant space is required to store the values when initializing the vertex object, O(1) aux space complexity.
            
        Total Space Complexity: O(1)
            Our aux space complexity is O(1) and our input is a single integer, which is also O(1), this gives us a total space
            complexity of O(1).
        """
        self.id = id
        self.edges = []
        self.discovered = None
        self.visited = None
        self.previous = None
        self.time_slot_id = None
    
    def add_edge(self, edge):
        """
        Function Description:
            Adds an edge to the vertex's edge list.
        
        Input:
            edge: an Edge object, the edge to add to the vertex
        
        Returns:
            None, adds edge to the vertex's edge list
        
        Time Complexity: O(1)
            While we are appending an edge to the list, we can assume that appending to a list is O(1) due to amortized complexity.
        
        Aux Space Complexity: O(1)
            Only a constant amount of additional space is required in the function, O(1) aux space complexity.
        
        * N = number of students
        Total Space Complexity: O(N)
            Since we are accessing the list of edges in the vertex and adding an edge to it, the list of edges stored in the vertex
            acts as our input. This has an upper bound of O(N) since the maximum number of edges a vertex can have is bounded by N.
            This is due to the fact that the the only nodes that have a dynamic number of edges are the timeslot nodes, where one timeslot
            can have M number of edges with M = N being the worst case if we have a valid allocation graph with M classes that only has
            a minimum of 1 student per class, and we have as many classes as students. Therefore, the total space complexity is O(N).
        """
        self.edges.append(edge)
        
class Edge:
    """
    An Edge class that is used to represent an edge in the flow network. Contains the source vertex (u), destination vertex (v), capacity, and flow.
    """
    def __init__(self, u, v, capacity, flow):
        """
        Function Description:
            Initializes an edge object with start vertex, end vertex, cost, and time.
          
        Input:
            u: an integer, the start vertex of the edge
            v: an integer, the end vertex of the edge
            capacity: an integer, the capacity of the edge
            flow: an integer, the the flow going through the edge
        
        Returns:
            None, initializes the edge object
        
        Time Complexity: O(1)
            Initializing edge object with start vertex, end vertex, capacity, and flow, which are all
            primitive values (integer), giving us time complexity of O(1)
        
        Total Space Complexity: O(1)
            Initializing edge object with just primitive values of integers, which only requires
            constant amount of additional space, giving us aux space complexity of O(1). Furthermore,
            input are also primitive values, so input space comp is O(1). This gives us total space comp of O(1)
        """
        self.u = u
        self.v = v
        self.capacity = capacity
        self.flow = flow
        
class ResidualEdge:
    """
    An Edge class that is used to represent an edge in the residual network. This edge will act as both a forward edge (balance) and a reverse edge (flow).
    The edge will also have pointers to the original edge in the original graph and its reverse edge in the residual network (forward has pointer to reverse,
    reverse has pointer to forward) this allows for easy updating during flow augmentation.
    """
    def __init__(self, u, v, weight):
        """
        Function Description:
            Initializes an edge object with start vertex, end vertex, cost, and time.
          
        Input:
            u: an integer, the start vertex of the edge
            v: an integer, the end vertex of the edge
            weight: the balance or flow of the edge, used in the residual network
        
        Returns:
            None, initializes the edge object
        
        Time Complexity: O(1)
            Initializing edge object with start vertex, end vertex, and weight, which are all
            primitive values (integer), giving us time complexity of O(1)
        
        Total Space Complexity: O(1)
            Initializing edge object with just primitive values of integers, which only requires
            constant amount of additional space, giving us aux space complexity of O(1). Furthermore,
            input are also primitive values, so input space comp is O(1). This gives us total space comp of O(1)
        """
        self.u = u
        self.v = v
        self.weight = weight
        self.reverse = None # this will be the reverse edge pointer in the residual network
        self.original_edge = None # this will be the original edge pointer in the original graph
        
class ResidualNetwork:
    """
    This class represents the residual network used in the Ford-Fulkerson algorithm. It is built from the original flow network and will duplicate
    the vertices and edges, but will convert the edges that has flow and capacity into forward edges (balance) and reverse edges (flow). The residual
    network will be used to find augmenting paths and augment the flow in both the residual network and the original network until 
    Fold-Fulkerson can no longer find an augmenting path from the source to the sink.
    """
    def __init__(self, graph):
        """
        Function Description:
            Initializes a residual network object from the original flow network graph. It creates a new set of vertices and edges
            that represent the residual network, where each edge is split into a forward edge (balance) and a reverse edge (flow).
        
        Input:
            graph: the original flow network graph which contains vertices and edges, in the context of the assignment
            this will be the CampusGraph object.
        
        Returns:
            None, initializes the residual network object with the vertices and edges
        
        * N = number of students, M = number of classrooms
        Time Complexity: O(N)
            The worst case time complexity for building the residual network is O(N), because we iterate through each vertex and its edges in the original graph.
            Based on our current graph model, source connect to N students, and each student will 5 edges to their top 5 time preferences
            and 1 edge to their intermediary node. The intermediary node itself will always have 15 edges that connect to the non-preferred time slots. Our time
            slot will be the only one with a "dynamic" number of edges since the number of classrooms (M) can vary. However, it is important to note that the number
            of classrooms will forever be bounded by N because for a valid allocation graph, the number of classrooms MUST be less than or equal to the number of students,
            since the minimum constraint for each classroom is 1 student (a positive number). Therefore, our time complexity will still be bounded by O(N).
        
        Aux Space Complexity: O(N)
            Similarly to the time complexity, the extra auxiliary space we need for the residual network is O(N), this is due to the fact that we are duplicating
            the vertices in the original graph and also duplicating the edges twice (forward and reverse edges). However, both the vertices and edges are bounded by N
            since the number of students will always be the dominant factor. This gives us an auxiliary space complexity of O(N + 2N) which simplifies to O(N).
        
        Input Space Complexity: O(N)
            The input space complexity is also O(N) since we are taking in the original graph which space is bounded by N, the number of students.
        
        Total Space Complexity: O(N)
            The total space complexity is calculated from our aux space complexity + our input space complexity, which is O(N) + O(N) = O(N).
         """
        self.vertices = [None] * len(graph.vertices)
        self.original_graph = graph
        
        # Initialize vertices in the residual network, this has a cost of O(N)
        for i in range(len(graph.vertices)):
            self.vertices[i] = Vertex(graph.vertices[i].id)
        
        # Generate the residual network, this entire operation has a cost of O(N)
        for vertex in graph.vertices:
            for edge in vertex.edges:
                # Create forward edge (capacity - flow)
                forward_edge = ResidualEdge(edge.u, edge.v, edge.capacity - edge.flow)
                forward_edge.original_edge = edge
                self.vertices[edge.u].add_edge(forward_edge)
                
                # Create reverse edge (flow)
                reverse_edge = ResidualEdge(edge.v, edge.u, edge.flow)
                reverse_edge.original_edge = edge
                self.vertices[edge.v].add_edge(reverse_edge)
                
                # Link edges to each other
                forward_edge.reverse = reverse_edge
                reverse_edge.reverse = forward_edge
    
    def reset(self):
        """
        Function Description:
            Resets the discovered, visited, and previous attributes of all vertices in the residual network.
            This is used to prepare the vertices for a new BFS search to find augmenting paths.
        
        * N = number of students
        Time Complexity: O(N)
            Our reset function iterates through all vertices in the residual network, which is bounded by N, the number of students.
            This boundary is explained in the initialization of the residual network, where we duplicate the vertices from the original graph, and since
            the number of students vertices is the dominant factor, our time complexity is O(N).
        
        Aux Space Complexity: O(1)
            Only additional constant space is required to reset the attributes of the vertices, giving us O(1) aux space complexity.
        
        Input Space Complexity: O(N)
            The input space complexity is O(N) since we are iterating through the vertices in the residual network, meaning the list of vertices, which is bounded
            by N is our input space complexity.
        
        Total Space Complexity: O(N)
            The total space complexity is aux space + input space which is O(1) + O(N), which gives us O(N) total space complexity.
        """
        for vertex in self.vertices:
            vertex.discovered = False
            vertex.visited = False
            vertex.previous = None
    
    def get_augmenting_path(self, source, target):
        """
        Function Description:
            Assuming a path exists from source to target, this function will return the path as a list of edges.
        
        Input:
            source: the id of the source vertex
            target: the id of the target vertex
        
        Returns:
            A list of edges representing the augmenting path from source to target.
        
        * N = number of students
        Time Complexity: O(N)
            The worst case time complexity is O(N) because we are traversing the path from target to source, the worst case that could happen is
            which in the worst case can be N edges long. This worst case time complexity occurs when the path traverses through every
            student vertex and their respective time slots due to pushbacks. When this happens, our path will be N edges long.
            
        Aux Space Complexity: O(N)
            The auxiliary space complexity is O(N) because we are storing the path in a list, which can be at most N edges long.
        
        Input Space Complexity: O(N)
            Taking in our source and target is O(1) since they are integers, however since we are accessing self.vertices, we also need
            to take into account the space complexity of the vertices, where the vertices are bounded by N, the number of students. This means
            that our input space complexity is O(N).
        
        Total Space Complexity: O(N)
            Adding up our aux space complexity with our input space complexity gives us O(N) + O(N) which simplifies to O(N).
        """
        path = []
        current = target
        while current != source:
            prev_edge = self.vertices[current].previous
            path.append(prev_edge)
            current = prev_edge.u
        
        path.reverse()
        return path
            
    def augment_flow(self, path):
        """
        Function Description:
            Augments the flow in the residual network along the specified path, does this by first finding the bottleneck capacity and adjusting
            the weight of the residual edges accordingly and then updating the flow in the original edges.
            
        Input:
            path: a list of edges representing the augmenting path from source to target
        
        Returns:
            None, updates the weight of residual edges and flow in the original graph's edges
        
        * N = number of students
        Time Complexity: O(N)
            The time complexity is O(N) since we are iterating through every edge in the path to find the bottleneck capacity and then updating the flow
            in both the residual edge and original edge. The worst case that can happen is that the path is N edges long, where the path is always bounded
            by the number of students, the dominant factor in our graph. Therefore, the time complexity is O(N).
        
        Aux Space Complexity: O(1)
            The function only requires an additional constant amount of space to store the value of the bottleneck and to edit the existing values of
            the edges, this gives us an aux space complexity of O(1).
        
        Input Space Complexity: O(N)
            The path taken in as an input is bounded by the number of students, N since the path can be at most N edges long, that means our worst case
            input space complexity is O(N).
        
        Total Space Complexity: O(N)
            The total space complexity is aux space + input space which is O(1) + O(N), which gives us O(N) total space complexity.
        """
        bottleneck = float('inf')
        
        # find the bottleneck in the path and update student assignments to their respective time slots
        for edge in path:
            bottleneck = min(bottleneck, edge.weight)
        
        # augmenting the flow in the residual network & original network
        for edge in path:
            if edge.u == edge.original_edge.u: # if source vertex is same as original edge, this is a forward edge (balance)
                edge.original_edge.flow += bottleneck # since we are reducing the capacity of the forward edge, that means flow in the original edge is increased
            else: # else its a reverse edge, so we are decreasing the flow in the original edge
                edge.original_edge.flow -= bottleneck
                
            # augmenting the edge and the "reverse" of the edge in the residual network
            edge.weight -= bottleneck
            edge.reverse.weight += bottleneck
            
        return bottleneck
    
    def has_augmenting_path(self, source, target):
        """
        Function Description:
            Checks if there is a path from source to target in the residual network, this is done by using BFS to find the most optimal
            path from source to target. Optimal in this sense only means that we are looking for a path that traverses the least number of edges.
            When a path is found, we will return True, otherwise we will return False.
            
        Input:
            source: the id of the source vertex
            target: the id of the target vertex
        
        Returns:
            True if an augmenting path exists from source to target, False otherwise.
        
        * N = number of students, M = number of classrooms
        Time Complexity: O(N)
            The time complexity of this function is O(N) since we are performing a BFS traversal of the residual network. We know that the time
            complexity of BFS is O(V + E), but for the context of our graph model, the number of vertices (V) is bounded by N, the number of students,
            and the number of edges (E) is also bounded by N since the only nodes that have a "dynamic" number of edges would be our time slot nodes,
            which can have at most N edges since for a valid model M <= N. This means that our time complexity is O(N + N) which is simplified
            to O(N).
        
        Aux Space Complexity: O(N):
            The auxiliary space complexity in this function is O(N) since we are storing our discovered vertices in a queue (deque) and the worst
            case maximum number of vertices that we can store at once in the queue is M where M <= N. This scenario happens when every class is connected
            to a singular timeslot node, meaning that when we visit the timeslot node we will have to add all the classrooms to the queue, which can be at most N.
            This gives us our aux space complexity of O(N).
        
        Input Space Complexity: O(N)
            The input space complexity of this function comes from our list of vertices in the residual network, which is bounded by N, the number of students.
        
        Total Space Complexity: O(N)
            The total space complexity is aux space + input space which is O(N) + O(N), which gives us O(N) total space complexity.
        """
        self.reset()
        
        # get the source and target vertices
        source = self.vertices[source]
        target = self.vertices[target]
        
        discovered_queue = deque()
        discovered_queue.append(source)
        source.discovered = True
        while len(discovered_queue) > 0:
            u = discovered_queue.popleft()
            u.visited = True
            
            for edge in u.edges:    
                if edge.weight == 0:
                    continue
                
                v = self.vertices[edge.v]
                if not v.discovered:
                    v.discovered = True
                    v.previous = edge
                    discovered_queue.append(v)
                    
                    if v == target: # if path is found to target, we can end bfs here
                        return True
                    
        return False

def ford_fulkerson(graph, source, target, prefilled_flow=0):
    """
    Function Description:
        The Ford-Fulkerson algorithm, an algorithm used to compute the maximum flow in a flow network. The algorithm computes the 
        maximum flow in a flow network by repeatedly finding augmenting paths from the source to the sink, and then augmenting the flow
        along those paths using the bottleneck capacity of the path. This is constantly repeated until no more augmenting paths can be found.
        
    Input:
        graph: the original flow network graph, in the context of the assignment this will be the CampusGraph object
        source: the id of the source vertex
        target: the id of the target vertex
        prefilled_flow: the initial flow in the network (if applicable), used to account for any pre-existing flow in the network.
    
    Returns:
        The maximum flow in the network, which is the total flow from the source to the sink.
    
    N = number of students, M = number of classrooms
    Time Complexity: O(N^2)
        The time complexity of the Ford-Fulkerson algorithm is O(N^2) in the worst case with N being the number of students. This is because the algorithm
        will find augmenting paths in the residual network using BFS, which has a time complexity of O(N) for each path. In a valid graph, the number of times
        we can find an augmenting path will be N times, since we are trying to allocate every student to a time slot and their classes, this means that we will
        run BFS N times, and with BFS having a complexity of O(N) and augment_flow also having a time complexity of O(N), we will get 
        O(N * 2N) complexity which we can simplify to O(N^2).
    
    Aux Space Complexity: O(N)
        The auxiliary space complexity is O(N) since we are creating a residual network from the original graph, which duplicates the vertices once and
        the edges twice. However, as previously explained both the vertices and edges are bounded by N, the number of students, where only the number of students
        and classes can vary in the context of the assignment. But due to the constraint of the minimum number of students that must be allocated to a classroom,
        we know that N >= M. With this in mind, we can also bound our edges by N since the maximum number of edges a timeslot can have is N, which happens when
        a timeslot is connected to every classroom and N = M, so our aux space complexity is O(N).
    
    Input Space Complexity: O(N)
        The input space complexity is O(N) since we are taking the original graph as an input and the space needed for that graph is O(N). The other
        parameters, source, target, and prefilled_flow are simply integers and they only require an additional constant amount of space.
        
    Total Space Complexity: O(N)
        The total space complexity is aux space + input space which is O(N) + O(N), which gives us O(N) total space complexity.
    """
    flow = prefilled_flow    
    residual_network = ResidualNetwork(graph)
    
    while residual_network.has_augmenting_path(source, target):
        path = residual_network.get_augmenting_path(source, target)
        flow += residual_network.augment_flow(path)
    
    return flow

class CampusGraph:
    """
    A class to represent the graph for the campus allocation problem. This is the original graph/flow network that will be used to run the Ford-Fulkerson algorithm.
    The class simply holds the vertices in a list and has a reference to the source and sink vertices for easy access. The graph will be used to build the residual network
    in the Ford-Fulkerson algorithm.
    """
    def __init__(self):
        """
        Function Description:          
          Initializes a graph object with an empty list of vertices and initializes two special vertices, the source
          and sink vertice. The source vertex is used to represent the starting point of the flow network and the sink vertex
          is used to represent the target point of the flow network.
        
        Input:
          None
          
        Returns:
          None, initializes the graph object with the vertices
        
        Time Complexity: O(1)
            Initializing the graph object is done in constant time since we are simply initializing an empty list and appending two vertex objects
            into it, which also take O(1) time each to create.
        
        Aux Space Complexity: O(1)
            Even though we are initializing a list of vertices, the space complexity is O(1) since during initialization we will only have two vertices
            in the list, the source and sink vertices.
        
        Total Space Complexity: O(1)
            Since we don't take in an input for the function and we are only initializing an empty list and adding two vertices into it, our time complexity
            is O(1).
        """
        self.vertices = []
        self.source = Vertex(0)
        self.sink = Vertex(1)
        self.vertices.append(self.source)
        self.vertices.append(self.sink)

def crowdedCampus(n, m, timePreferences, proposedClasses, minimumSatisfaction):
    """
    Function Description:
        This function implements the Ford-Fulkerson algorithm to find the optimal allocation of students to classrooms based on their time 
        preferences and the proposed classes for each timeslot. The function will try to maximize student satisfaction while adhering to the
        constraints of classroom capacities and minimum satisfaction requirements.
    
    Approach Description:
        The function will do the following steps to solve the allocation problem:
        -===================================================PREPROCESSING========================================================-
            1. Our preprocessing involves the creation of the original flow network, which is our CampusGraph object that will hold all the vertices and edges.
            2. When creating our nodes and edges, there are 7 types of nodes that will be created:
                2a. Source and Sink node, these will be the starting and ending points of our flow network.
                2b. Student nodes, these will represent each student in the flow network, students will have edges to their top 5 preferred time slots during initialization,
                where later on the edge to the intermediary node will be added after the first run of Ford-Fulkerson.   
                2c. Intermediary student nodes, these nodes will connect to the student's non-preferred time slots.
                2d. Time slot nodes, these will represent the 20 time slots available for classes, it will have edges to the classes that are proposed for that specific time slot.
                2e. Classroom nodes, these will represent the classrooms available for classes, each classroom will have edges to the sink with a capacity of the minimum number
                of students and an edge to the max constraint node with a capacity of the excess capacity of the classroom
                2f. Max constraint node, this will be used to handle excess capacity in the classrooms, it will connect to the sink with a capacity of n - cl_min_constraint,
                this effectively constrains the flow in the network so that the sink can only take in an equivalent amount of flow to the number of students.
            
            Why is the graph modelled in such a way?
            - The graph is modelled in such a way to ensure that the students will always prioritize their top 5 time preferences first since with the direct edge,
            the path traversing the preferred time slots will always be shorter than the path traversing the non-preferred time slots. Furthermore, running our first
            Ford-Fulkerson with only the preferred time slots will ensure that Ford-Fulkerson can use the backward edges to deallocate and reallocate students when necessary.
            - The max-pool node is necessary to handle the excess capacity of the classroom, since the classrooms have a minimum (which needs to be fulfilled) and a maximum
            to handle excess students. The direct edge to sink the classroom has with the minimum number of students as capacity ensures that for each class, we will
            fill up the minimum number of students in every class first since it will always be the shortest path to the sink as opposed to taking the path with the max-pool node.
            - Furthermore, the edge from the max-pool node to the sink with a capacity of n - cl_min_constraint ensures that the flow in the network is bounded by our number of
            students, ensuring that there will not be a "greedy edge" where all students get flowed to a single class, since the max-pool node will only allow as much flow
            to the sink as our excess students after the minimum constraints are satisfied.
                
        -===================================================MAIN LOGIC========================================================-
            3. After preprocessing, we run our first Ford-Fulkerson to try and allocate as many students as posssible to their preferred time slots.
            4. After the first run of Ford-Fulkerson, we will have theoretically the maximum amount of students allocated to their preferred time slots, however
            some students may not have been allocated to any time slot at all, so we will add edges from students to their intermediary, allowing them to allocate to non
            preferred time slots.
            5. Afterwards, we run our second Ford-Fulkerson, and if the allocation graph is valid, then all students should be allocated to their respective time slots.
            6. If flow does not equal to n, that means not all students could be allocated, so None is returned, and if flow = n, that means that all students were successfully
            allocated and the class minimum constraints were satisfied since the flow from the source to the sink is equal to the number of students.
            
        -===================================================POSTPROCESSING========================================================-
            7. For our postprocessing, we can simply iterate through the student nodes and check their outgoing flow to find the timeslot and class they were allocated to.
            8. When we find the class the student should be allocated to, we store this information in a list, allocation, which we then return when all students are processed.               
        
    Input:
        n: an integer, the number of students
        m: an integer, the number of classrooms
        timePreferences: a list of lists, where each inner list contains the time preferences of a student (permutation set {0, 1, ..., 19})
        proposedClasses: a list of lists, where each list contains (timeslot, min_students, max_students) for each classroom
        minimumSatisfaction: an integer, the minimum number of students that must be satisfied with their time slot allocation (in their top 5)
    
    Returns:
        A list of integers representing the allocated class for each student, or None if the allocation that meets the constraints is not possible.
    
    * N = number of students, M = number of classrooms
    Time Complexity: O(N^2)
        The time complexity of the CrowdedCampus mainly comes from our Ford-Fulkerson calls. These are the major steps that contribute to our time complexity:
        
        1. Preprocessing: Creating all the vertices and edges in the CampusGraph has a complexity of O(N + M), where we can simplify this to O(N) due to the
        fact that for a graph to be valid, N has to be greater than or equal to M (N >= M) since each classroom has a minimum of 1 student. This means that
        no matter how many classrooms we have, the number of students will always be the dominant factor in our graph.
        
        2. Main Logic: Since we run Ford Fulkerson twice, the time complexity of our main logic is O(2N^2), but since we can ignore constants that means
        our complexity is O(N^2). The explanation on why the time complexity of Ford-Fulkerson is O(N^2) is explained in the Ford-Fulkerson algorithm, which is
        because of the fact we run BFS N times since we need to allocate N students to their timeslots and classes.
        
        3. Postprocessing: The postprocessing step has a time complexity of O(N^2) since we are iterating through each and every student to check their
        edge flow and finding the allocated timeslot for each student. Then, we will iterate through the edges of the timeslot to allocate the student to a class.
        This whole operation will take O(N^2) time since we are iterating through N students and for each student, we will be iterating through the edges of the
        timeslot which at worst can also have N edges. This gives us a time complexity of O(N * N) = O(N^2).
        
        Adding up the time complexity for our preprocessing, main logic, and postprocessing steps, we get a complexity of O(N + N^2 + N^2) which simplifies to O(N^2).
    
    Aux Space Complexity: O(N)
        The auxiliary space complexity of our crowdedCampus is O(N) because of the following reasons:
            1. The CampusGraph object we create will hold all the vertices and edges, which are bounded by N, the number of students, the total space complexity
            this object will take is O(N).
            2. The Ford-Fulkerson algorithm will create a residual network from the CampusGraph, which will also take O(N) space since it duplicates the vertices and edges.
            3. The postprocessing step will create a result list of length N to hold the allocated class for each student, which also takes O(N) space.
        
        This means that for our auxiliary space, we have O(N) + O(N) + O(N) which is simplified to O(N) space complexity.
    
    Input Space Complexity: O(N)
        Based on our input, the dominant factor of our input would be the timePreferences list, which is a list of size N. This is because we know that the number of students
        for a valid allocation graph must be greater than or equal to the number of classrooms (N >= M), so the timePreferences list will always be the largest input. This gives
        us the input space complexity of O(N).
    
    Total Space Complexity: O(N)
        Adding together our aux and input space complexity gives us O(N) + O(N) which is simplified to O(N), giving us our total space complexity.
    """
    # initialize vertex indices
    stu_start_vertex = 2  # after source (0) and sink (1)
    stu_intermediary_start_vertex = stu_start_vertex + n # intermediary vertices for students, connects to the non-preferred time slots of each student
    ts_start_vertex = stu_intermediary_start_vertex + n # time slot vertices, connects to the classrooms
    cl_start_vertex = ts_start_vertex + 20  # 20 possible timeslots 
    global_max_constraint_vertex = cl_start_vertex + m # max constraint vertex (or a max pool) connects to the sink
    cl_min_constraint = 0  # to keep track of the total minimum students required across all classes
    
    campus = CampusGraph()
    
    # if there are more classes than students, minimum constraint is not met (each class has min of 1 student)
    if m > n:
        return None
    
    # create student nodes
    for i in range(n):
        new_student_node = Vertex(stu_start_vertex + i)
        campus.vertices.append(new_student_node)
        
        # source to student edge with capacity 1
        campus.source.add_edge(Edge(campus.source.id, new_student_node.id, 1, 0))
    
    # create intermediary student nodes
    for i in range(n):
        intermediary_node = Vertex(stu_intermediary_start_vertex + i)
        campus.vertices.append(intermediary_node)
    
    # create time slot nodes
    for i in range(20):
        timeslot_node = Vertex(ts_start_vertex + i)
        
        # attributes used in postprocessing to find the allocated class for each student
        timeslot_node.class_edges = []
        timeslot_node.class_flow = []
        
        campus.vertices.append(timeslot_node)
    
    # connect student nodes to their time preferences, the top 5 will be a direct connection and
    # the non preferred timeslots will be connected through intermediary nodes
    # this is done so our students prioritize the preferred timeslots first
    for i in range(n):
        new_student_node = campus.vertices[stu_start_vertex + i]
        intermediary_node = campus.vertices[stu_intermediary_start_vertex + i]
        
        # creating direct edges to the top 5 preferred time slots
        for pref_num in range(min(5, len(timePreferences[i]))):
            time_slot = timePreferences[i][pref_num]
            new_student_node.add_edge(Edge(new_student_node.id, ts_start_vertex + time_slot, 1, 0))
        
        # intermediary to all time slots
        for time_slot in timePreferences[i]:
            intermediary_node.add_edge(Edge(intermediary_node.id, ts_start_vertex + time_slot, 1, 0))
    
    # create the classroom nodes and connect the timeslot nodes to the classrooms
    for i in range(m):
        classroom_node = Vertex(cl_start_vertex + i)
        campus.vertices.append(classroom_node)
        cl_min_constraint += proposedClasses[i][1]  # update the minimum constraint
        
        timeslot_id = proposedClasses[i][0]
        min_students = proposedClasses[i][1]
        max_students = proposedClasses[i][2]
        
        # connect timeslot to classroom with the respective's classroom max capacity
        timeslot_node = campus.vertices[ts_start_vertex + timeslot_id]
        ts_to_cl_edge = Edge(timeslot_node.id, classroom_node.id, max_students, 0)
        timeslot_node.add_edge(ts_to_cl_edge)
        
        # extra attributes for postprocessing to find the student's allocated class
        timeslot_node.class_edges.append(ts_to_cl_edge)
        timeslot_node.class_flow.append(0)
    
    # check if the classes minimum constraint can be satisfied
    if cl_min_constraint > n:
        return None
    
    # max constraint node (handles excess capacity)
    max_constraint_node = Vertex(global_max_constraint_vertex)
    campus.vertices.append(max_constraint_node)
    
    # create edges from classrooms to the max constraint node and sink
    for i in range(m):
        classroom_node = campus.vertices[cl_start_vertex + i]
        
        min_students = proposedClasses[i][1]
        max_students = proposedClasses[i][2]
        excess = max_students - min_students
        
        # connect classroom directly to the sink with their minimum student constraint as capacity
        classroom_node.add_edge(Edge(classroom_node.id, campus.sink.id, min_students, 0))
        
        # classroom to max constraint node to "pool" in the excess students
        classroom_node.add_edge(Edge(classroom_node.id, max_constraint_node.id, excess, 0))
    
    # connect constraint to sink
    max_constraint_node.add_edge(Edge(max_constraint_node.id, campus.sink.id, n - cl_min_constraint, 0))
    
    # First run of Ford-Fulkerson:
    # The first run tries to maximize the allocation of students to their preferred timeslots.
    students_allocated = ford_fulkerson(campus, campus.source.id, campus.sink.id)
    
    # adding connection from student to their intermediary nodes to allow the students to allocate to non preferred timeslots
    for i in range(n):
        student_node = campus.vertices[stu_start_vertex + i]
        intermediary_node = campus.vertices[stu_intermediary_start_vertex + i]
        
        student_node.add_edge(Edge(student_node.id, intermediary_node.id, 1, 0))
        
    # Second run of Ford-Fulkerson:
    # Attempts to allocate the rest of the students that couldnt be allocated to their preferred timeslots to their non-preferred timeslots
    # through the intermediary nodes.
    students_allocated = ford_fulkerson(campus, campus.source.id, campus.sink.id, prefilled_flow=students_allocated)
    
    # if the number of students allocated is less than the total number of students, allocation is not possible
    if students_allocated < n:
        return None
    
    # post processing where we find the allocated class and number of satisfied students
    allocation = [None] * n
    satisfied_students = 0
    
    for i in range(n):
        student_id = stu_start_vertex + i
        student_node = campus.vertices[student_id]
        
        # checking for which node the student is connected to
        for edge in student_node.edges:
            if edge.flow == 1:
                
                # checking if the student is directly connected to a time slot node
                if edge.v >= ts_start_vertex and edge.v < cl_start_vertex:
                    student_node.time_slot_id = edge.v
                    satisfied_students += 1
                    break
                
                # else the student is connected to an intermediary node (the bottom 15 preferences)
                elif edge.v >= stu_intermediary_start_vertex and edge.v < ts_start_vertex:
                    intermediary_node = campus.vertices[edge.v]
                    
                    # need to check each edge of the intermediary node to find the time slot they were allocated to
                    for edge in intermediary_node.edges:
                        if edge.flow == 1 and edge.v >= ts_start_vertex and edge.v < cl_start_vertex:
                            student_node.time_slot_id = edge.v
                            break
        
        # the time slot node the student was allocated to
        timeslot_node = campus.vertices[student_node.time_slot_id]
        
        # allocating the student to a class based on the flow of the edges from the timeslot node
        for j in range(len(timeslot_node.class_edges)):
            if timeslot_node.class_edges[j].flow > timeslot_node.class_flow[j]:
                class_id = timeslot_node.class_edges[j].v - cl_start_vertex
                allocation[i] = class_id
                timeslot_node.class_flow[j] += 1
                break
    
    # if not enough students are satisfied, return None
    if satisfied_students < minimumSatisfaction:
        return None
        
    return allocation

# =============================== START OF QUESTION 2 ================================

"""
NOTE: Disclaimer on why Trie was not used for Question 2

While brainstorming for A2, the usage of Trie instantly came to mind as a potential solution as it has always been taught
as a more optimal way to do string matching problems, especially when it comes to checking for prefixes and suffixes. However, trying to implement
a Trie-based solution, I realized that getting a solution within aux space complexity of O(X) was going to be quite complicated and would
require quite a bit of logic to figure out. The aux complexity requirement effectively rendered a recursion based approach impossible since
the recursive calls would take up space in the recursive stack and in some cases will break the aux space complexity requirement.

This means that the only viable solution was to do it iteratively, which is what I tried doing. However, I quickly realized that the time complexity
of the question being O(J * N) is lenient enough for me to not use a Trie, we can instead use a simple iterative approach with a list of words
and check each word against the sus_word to see if it has a Levenshtein Distance of 1. By comparing it character by character and ensuring that
we do not check words that have different lengths, we can easily fit into the O(J * N) time complexity requirement with just a list. Furthermore,
the aux space complexity of O(X) is also satisfied since the only extra space required for this approach is to store the words that have a 
Levenshtein Distance of 1 into the result lits before returning it.

Therefore, I decided to go with the simple iterative approach with the list of words since it fit both time and aux space complexity requirements
for both functions required for Question 2.
"""

class Bad_AI:
    """
    The class/data structure that is used to check whether a sus word have a Levenshtein Distance of 1 from any word stored in the class.
    """
    def __init__(self, list_words):
        """
        Function Description:
            Initializes the Bad_AI class with a list of words to check against, the class will store the list of words in a list so that we can
            easily access every word that we currently know of.
        
        Input:
            list_words: a list of words that the AI knows of, this will be used to check against the sus_word to see if it has a Levenshtein Distance of 1.
        
        Returns:
            None, initializes the Bad_AI object with the list of words
        
        * N = number of words in the input list (len(list_words)), C = sum of all characters in the input list
        Time Complexity: O(1)
            The time complexity for the initialization of our Bad_AI class is O(1) since we are simply storing the list of words in our variable, we are not
            appending the words inside the input list inside of another list, we are instead simply storing the reference to the input list in our class variable.
            This operation itself takes constant time, O(1), since we are not performing any operations on the list.
        
        Aux Space Complexity: O(1)
            The auxiliary space complexity for this function will simply be O(1) since we are only storing a reference to the input list of words in our class variable,
            saving this reference will only take an additional constant amount of space, O(1).
        
        Input Space Complexity: O(N)
            The input space complexity is O(N) since we are taking in a list of words (string) as input, where N is the number of words in the list.
            Each word in the list can be of varying lengths, but the input space complexity is still O(N) since we are only storing the reference to the list and not
            the actual words themselves. Having O(N) as our input space complexity is more fitting for the current approach used.
        
        Total Space Complexity: O(N)
            The total space complexity for the initialization of the Bad_AI class will be O(N) since it will be the input space + our aux space, which is
            O(N) + O(1), simplifying our total space complexity to O(N).
        
        Justification on complexity:
            The complexity of our input space and our total space is set to be O(N) because we are storing the reference to the input list of words in our class variable,
            we know that the value of N will always be smaller or equal to the value C (N <= C), this means that N will be the tighest bound we can give to our input
            space and total space complexity. The reason we do not use C as the bound is because the input space complexity is defined by the number of elements in the input 
            list, not the sum of all characters in the input list.
            
            On the other hand, if we were to use an actual Trie data structure to store the words then we would have a different space complexity, primarily for the
            aux space complexity as we would be individually storing each character of the words in the Trie nodes where O(C) would be a perfect fit. However, due to the 
            current approach used, O(N) is the most fitting bound we can give to our input space and total space complexity.
        """
        self.word_list = list_words

    def check_word(self, sus_word):
        """
        Function Description:
            Checks if the given sus_word has a Levenshtein Distance of exactly 1 from any word our class knows of (the words stored in self.word_list),
            the function will return a list of words that "match" this criteria of Levenshtein Distance of 1.
        
        Approach Description:
            1. To find the words that have a Levenshtein Distance of 1 from the sus_word, we will iterate through each word in our class's word list.
            2. If we see that the length of the word being checked is not the same as the sus_word, we will skip it since the Levenshtein Distance
            cannot be 1 if the lengths are not the same.
            3. For words that have the same length as the sus_word, we will iterate through each character of both words at the same time and compare
            them one by one until the end of the word is reached.
            4. Whenever we find a mismatch between the characters, we will increment a counter (mismatches) that keeps track of the number of
            mismatches we currently have for the current word.
            5. If at any point we find that the number of mismatches is greater than 1, then we can break out of the loop since we know that
            the Levenshtein Distance cannot be 1 if there are more than 1 mismatches.
            6. After we finish iterating through each character, we will check if the number of mismatches is exactly 1 (it can only be 0 or 1) and
            if it is, we will append the word to our result list since it has a Levenshtein Distance of 1 from the sus_word.
        
        Input:
            sus_word: the word we want to check against the words we know
        
        Returns:
            a list of words that have a Levenshtein Distance of exactly 1 (for substitution) from the sus_word, or an empty list if no such words exist.
        
        * N = number of words in our class (len(self.word_list)) 
        * J = length of the sus_word
        * C = sum of all characters in the words in self.word_list
        * X = number of characters in the words that have a Levenshtein Distance of 1 from the sus_word.
        Time Complexity: O(N * J)
            The time complexity of this function comes from our two for loops that are required to check each word in our class against the sus_word. The first
            loop allows us to iterate through each word in our class, which is O(N) complexity. The second loop allows us to iterate through each character
            in the sus_word, which has a complexity of O(J) since our sus_word is length J. A slight optimization is also made to break out of the second loop if 
            we find more than 1 mismatch since that means the condition will never be fulfilled and we can stop checking the rest of the characters. 
            This gives us a total time complexity O(N * J).
        
        Aux Space Complexity: O(N)
            Every operation in this function only requires an additional constant amount of space except for appending words that fit the criteria to the result list.
            The result list will hold the words that have a Levenshtein Distance of 1 from the sus_word, this means that in the worst case we will be returning
            every word in our class as a result if the sus word has a Levenshtein Distance of 1 from every word in our class. This gives us a complexity of O(N)
            for the aux space complexity where N is the number of words in our class (len(self.word_list)).
            
            One thing to note is that the aux space complexity can also be O(X) with X being the number of characters in the words in the returned list, but since
            we are not storing the words themselves but rather the references, saying that the aux space complexity is O(N) is fitting for the scenario and is a 
            tighter bound than O(X) since N <= X as every word will always have atleast 1 character.
        
        Input Space Complexity: O(J + N)
            The input space complexity of this function is O(J + N) since we are taking the sus word (a string) of length J and we are also accessing our
            self.word_list which has a size of N. This means that the input space complexity is O(J + N) since we are taking into account the space required for both
            things in our complexity. 
        
        Total Space Complexity: O(J + N)
            We can calculate the total space complexity by adding the aux space complexity and the input space complexity, where we have O(N) + O(J + N) which can be
            simplified to O(J + N) since it is the dominant factor.
        """
        result = []
        # looping through each word in our list
        for i in range(len(self.word_list)):
            # skip the word if its not the same length as the sus_word
            if len(self.word_list[i]) != len(sus_word):
                continue
            else:
                mismatches = 0 # keep track of num of mismatches
                for j in range(len(sus_word)): # loop through each character
                    if self.word_list[i][j] != sus_word[j]: # compare each character
                        mismatches += 1
                    if mismatches > 1: # we can stop checking if more than 1 mismatch is found
                        break
                if mismatches == 1: # if exactly 1 mismatch is found, add to result, Levenshtein Distance of 1 for substitution
                    result.append(self.word_list[i])
        
        return result