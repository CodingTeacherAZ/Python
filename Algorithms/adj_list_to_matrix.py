def adjacency_list_to_matrix(adj_list:dict) -> list:
    # find the number of nodes
    number_of_nodes = len(adj_list)
    for connection_list in adj_list.values():
        for node_value in connection_list:
            if node_value + 1 > number_of_nodes:
                number_of_nodes = node_value +1
    
    # Construct matrix using 1 for edge
    adj_matrix = [[0] * number_of_nodes for _ in range(number_of_nodes)]
    for node_value, connection_list in adj_list.items():
       
        if not connection_list:
            edges = []
        else: 
            edges = [0] * number_of_nodes
            for connection in connection_list:
                    edges[connection] = 1
            adj_matrix[node_value] = edges
   
    # print the matrix
    for row in adj_matrix:
        print(row)

    # return the matrix
    return adj_matrix


#tests
adjacency_list_to_matrix({0: [1, 2], 1: [2],2: [0, 3],3: [2]})
adjacency_list_to_matrix({0: [2], 1: [2, 3], 2: [0, 1, 3], 3: [1, 2]})
adjacency_list_to_matrix({0: [1], 1: [0]})
adjacency_list_to_matrix({0: [], 1: [], 2: []})
