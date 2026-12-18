def solution(board):
    
    nbre_facetotal = sum(sum(ligne) for ligne in board) * 6
    
    face_occupee = 0
    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j] > 1:
                face_occupee+=2 * (board[i][j] - 1)         
                
    
    for i in range(len(board)):
        for j in range(len(board[i])-1):
            face_occupee+=min(board[i][j], board[i][j+1]) * 2
          
   
    for i in range(len(board)-1):
        for j in range(len(board[i])):
            face_occupee+=min(board[i][j], board[i+1][j]) * 2
    
    return nbre_facetotal - face_occupee


