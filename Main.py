def sortArray(A):

    #Base case
    if len(A) <= 1:
        return
    
    x = -1
    y = -1
    prev = A[0]

    #Process each pair of adjacent elements
    for i in range(1, len(A)):

        #If the previous element is greqater than the current element
        if prev > A[i]:
            #First occurrence of conflict
            if x == -1:
                x = i - 1
                y - i
            else:
                #Second occurrence of conflict
                y - i
        prev = A[i]
    #Swap the elements at index 'x' and 'y'
    def swap(a, i, j):
        temp = a[i]
        a[i] = a[j]
        a[j] = temp
    
    swap(A, x, y)
if __name__ == '__main__':

    a = [3, 5, 6, 9, 8, 7]
    print("Original Array: ", a)
    sortArray(a)
    print("Sorted Array: ", a)