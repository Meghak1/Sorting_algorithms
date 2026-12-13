
# **Selection Sort**

## **1. Introduction**

Selection Sort is a simple comparison-based sorting algorithm that sorts an array by repeatedly selecting the smallest element from the unsorted portion and placing it at the beginning of the unsorted portion.

It divides the array into two parts:

1. Sorted portion: Elements that are already in their correct positions.
2. Unsorted portion: Elements that are yet to be sorted.

The algorithm repeatedly finds the minimum element from the unsorted portion and swaps it with the first element of that portion.

## **2. Working Principle**

1. Start from the first index of the array.
2. Assume the current index contains the minimum element.
3. Store the current index in `min_index`.
4. Traverse the remaining unsorted elements.
5. Compare each element with the current minimum element.
6. If a smaller element is found, update `min_index`.
7. After completing the inner loop, swap the minimum element with the element at the current index.
8. Move to the next index.
9. Repeat until the entire array is sorted.

## **3. Python Implementation**

```
def select(mums):    for i in range(0, len(mums)):        min_index = i        for j in range(i + 1, len(mums)):            if mums[j] < mums[min_index]:                min_index = j        mums[min_index], mums[i] = mums[i], mums[min_index]    return mumsmums = [1, 3, 5, 4, 2, 7, 9, 6]res = select(mums)print(res)
```

Output:

```
[1, 2, 3, 4, 5, 6, 7, 9]
```

## **4. Dry Run**

Input:

```
mums = [1, 3, 5, 4, 2, 7, 9, 6]
```

| Pass | Minimum element | Array after swapping     |
| ---- | --------------- | ------------------------ |
| 1    | 1               | [1, 3, 5, 4, 2, 7, 9, 6] |
| 2    | 2               | [1, 2, 5, 4, 3, 7, 9, 6] |
| 3    | 3               | [1, 2, 3, 4, 5, 7, 9, 6] |
| 4    | 4               | [1, 2, 3, 4, 5, 7, 9, 6] |
| 5    | 5               | [1, 2, 3, 4, 5, 7, 9, 6] |
| 6    | 6               | [1, 2, 3, 4, 5, 6, 9, 7] |
| 7    | 7               | [1, 2, 3, 4, 5, 6, 7, 9] |

Final sorted array:

```
[1, 2, 3, 4, 5, 6, 7, 9]
```

## **5. Time Complexity**

| Case         | Time Complexity | Explanation                                                                      |
| ------------ | --------------- | -------------------------------------------------------------------------------- |
| Best case    | O(n²)           | Even if the array is already sorted, comparisons are still performed.            |
| Average case | O(n²)           | The algorithm searches the remaining unsorted portion in every pass.             |
| Worst case   | O(n²)           | The algorithm performs the same number of comparisons regardless of input order. |

### **Number of Comparisons**

For an array containing `n` elements:

- First pass: n - 1 comparisons
- Second pass: n - 2 comparisons
- Third pass: n - 3 comparisons
- Last pass: 1 comparison

Total comparisons:

\\[ (n-1)+(n-2)+\cdots+1 \\]

\\[ \frac{n(n-1)}{2} \\]

Therefore, time complexity is:

\\[ O(n^2) \\]

## **6. Space Complexity**

**Auxiliary Space: O(1)**

- Selection sort is an in-place sorting algorithm.
- It does not require an additional array.
- It uses only a few extra variables, such as `i`, `j`, and `min_index`.
- The original array is modified directly.

## **7. Important Properties**

| Property                  | Selection Sort               |
| ------------------------- | ---------------------------- |
| Algorithm type            | Comparison-based             |
| Sorting technique         | Selection                    |
| Time complexity (Best)    | O(n²)                        |
| Time complexity (Average) | O(n²)                        |
| Time complexity (Worst)   | O(n²)                        |
| Auxiliary space           | O(1)                         |
| In-place                  | Yes                          |
| Stable                    | No (standard implementation) |
| Adaptive                  | No                           |
| Number of swaps           | At most n - 1                |
| Number of comparisons     | n(n - 1)/2                   |

## **8. Advantages**

1. Simple and easy to implement.
2. Requires very little additional memory.
3. Performs fewer swaps compared to many other basic sorting algorithms.
4. Works well for small datasets.
5. Does not require additional space proportional to the input size.

## **9. Disadvantages**

1. Time complexity is O(n²) even when the array is already sorted.
2. Not suitable for large datasets.
3. Standard selection sort is not stable.
4. Does not adapt to partially sorted input.
5. Generally slower than efficient algorithms such as Merge Sort and Quick Sort for large datasets.

## **10. Important Interview Questions**

**1. Why is Selection Sort called Selection Sort?**

Because it repeatedly selects the minimum element from the unsorted portion and places it in its correct position.

**2. Why is the best-case time complexity O(n²)?**

Because even if the array is already sorted, the algorithm still compares every element in the unsorted portion to find the minimum.

**3. Is Selection Sort an in-place algorithm?**

Yes. It sorts the original array without requiring another array.

**4. Is Selection Sort stable?**

No. The standard implementation is not stable because swapping can change the relative order of equal elements.

**5. How many swaps does Selection Sort perform?**

At most n - 1 swaps, one for each pass where the minimum element is placed in its correct position.

**6. What is the difference between Selection Sort and Bubble Sort?**

- Selection Sort finds the minimum element and performs one swap per pass.
- Bubble Sort repeatedly compares adjacent elements and swaps them when they are in the wrong order.

**7. Is Selection Sort adaptive?**

No. Its number of comparisons does not decrease when the input is already sorted.

**8. Can Selection Sort be used for descending order?**

Yes. Instead of finding the minimum element, find the maximum element in each pass and place it at the beginning of the unsorted portion.

## **11. Key Takeaways**

- Selection Sort repeatedly finds the minimum element.
- `min_index` stores the index of the smallest element, not its value.
- The inner loop starts from `i + 1` because the current index is already assumed to contain the minimum.
- The swap happens after the inner loop completes.
- Each pass places one element in its correct position.
- It performs O(n²) comparisons and uses O(1) auxiliary space.
- It is not stable in its standard implementation.

## **12. When to Use Selection Sort**

Selection Sort can be useful when:

- The dataset is small.
- Memory usage needs to be minimal.
- The number of writes or swaps should be limited.

For large datasets, algorithms such as Merge Sort, Quick Sort, or Heap Sort are generally more suitable.
