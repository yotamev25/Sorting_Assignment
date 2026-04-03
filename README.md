##**Sorting Assignment.**

### **Students names:**
* Yotam Even (ID: 325366771)
* Yehonathan Messing (ID: 215333584)

### ***Selected Algorithms:***
* Insertion sort. (3)
* Merge sort. (4)
* Quick sort. (5)

## ***Results:***
###**Result 1 :**
**Algorithm performance on random arrays:**
![Result 1](result1.png)

We tested and compared the performance of each of the three 
sorting algorithms (Insertion, Merge & Quick) sorting random sorted arrays with sizes between 100 - 5000.
The results of our tests are featured in the result1 figure.

As seen in the graph, **Insertion Sort** exhibits a rapid, quadratic growth rate. This physically demonstrates its O(N^2) time complexity. In contrast, **Merge Sort** and **Quick Sort** maintain a much flatter growth curve, visually confirming their superior O(N log N) efficiency on random data.

### **Result 2 :**
**Algorithm performance on nearly sorted arrays (5% noise):**
![Result 2](result2.png)

For this experiment, we initialized sorted arrays and introduced a 5% noise level (randomly swapping 5% of the elements) to test how partial order affects the system's sorting runtime.

**Analysis of the changes:**  
The most dramatic difference compared to the first experiment is the performance of **Insertion Sort**.  
Its running time dropped significantly(from ~0.5 seconds to ~0.038 seconds for N=5000).   
This occurs because Insertion Sort is highly adaptive. When an array is already nearly sorted, the algorithm's inner `while` loop terminates almost immediately for most elements, effectively making the algorithm behave like a linear scanner rather than a quadratic.
This results in a practical time complexity much closer to its best-case scenario of O(N).

**Merge Sort** and **Quick Sort** remained extremely fast and largely unaffected.   
**Merge Sort** is inherently "blind" to the initial order of the data and always performs O(N log N) operations.
Since our **Quick Sort** implementation utilizes a randomly chosen pivot, it effectively prevents the O(N^2) worst-case scenario of sorting on nearly sorted arrays.  
This allows the algorithm to maintain its high O(N log N) efficiency.