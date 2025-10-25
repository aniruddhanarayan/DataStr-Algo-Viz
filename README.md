# Algorithm Visualizer MVP
**Created for: Aniruddha Narayan**

## 🚀 Features

This interactive web application demonstrates three fundamental algorithm categories:

### 1. **Merge Sort**
- **Regular Merge Sort**: Classic divide-and-conquer sorting
- **Multithreaded Merge Sort**: Parallel processing for improved performance
- Time Complexity: O(n log n)
- Space Complexity: O(n)

### 2. **String Matching**
- **Naive Algorithm**: Brute force pattern matching - O(n×m)
- **Rabin-Karp Algorithm**: Hash-based efficient searching - O(n+m) average
- Visual highlighting of found patterns

### 3. **Travelling Salesman Problem (TSP)**
- **Brute Force**: Exact solution trying all permutations - O(n!)
- **Dynamic Programming (Held-Karp)**: Exact with memoization - O(n²×2ⁿ)
- **Nearest Neighbor**: Greedy approximation - O(n²)
- **2-Opt Improvement**: Local search optimization - O(n²) per iteration

## 📦 Installation

1. **Install Python dependencies:**
```bash
pip install -r requirements.txt
```

## 🎯 Usage

1. **Start the Flask server:**
```bash
python app.py
```

2. **Open your browser and navigate to:**
```
http://localhost:5000
```

3. **Interact with the algorithms:**
   - Enter your own data or use the quick test cases
   - Select algorithm variants
   - Click "Run" to see results with execution time
   - View visual explanations and complexity analysis

## 🧪 Test Cases Included

### Merge Sort
- Already sorted array
- Reverse sorted array
- Large random array (20 elements)
- Array with duplicates

### String Matching
- DNA sequence matching
- Book text search
- Code search
- No match example

### TSP
- 4 cities (small dataset)
- 5 cities (medium dataset)
- 6 cities (large dataset)
- Symmetric distance matrix

## 📊 Algorithm Complexities

| Algorithm | Time Complexity | Space Complexity |
|-----------|----------------|------------------|
| Merge Sort | O(n log n) | O(n) |
| Naive String Matching | O(n×m) | O(1) |
| Rabin-Karp | O(n+m) avg | O(1) |
| TSP Brute Force | O(n!) | O(n) |
| TSP Dynamic Programming | O(n²×2ⁿ) | O(n×2ⁿ) |
| TSP Nearest Neighbor | O(n²) | O(n) |
| TSP 2-Opt | O(n²) per iteration | O(n) |

## 🎨 Features

- **Beautiful modern UI** with gradient backgrounds
- **Real-time execution time measurement**
- **Visual highlighting** of results
- **Interactive controls** for all algorithms
- **Pre-loaded test cases** for quick testing
- **Detailed explanations** of each algorithm
- **Complexity analysis** displayed for each method
- **Responsive design** works on all devices

## 🛠️ Technologies Used

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, Vanilla JavaScript
- **Algorithms**: Pure Python implementations
- **Threading**: Python's threading module for parallel processing

## 📝 Code Structure

```
.
├── app.py                  # Flask backend with all algorithm implementations
├── templates/
│   └── index.html         # Frontend UI with interactive controls
├── requirements.txt       # Python dependencies
└── README.md             # This file
```

## 🎓 Educational Value

This MVP is perfect for:
- Computer Science students learning algorithms
- Understanding time/space complexity trade-offs
- Comparing exact vs. approximation algorithms
- Visualizing algorithm performance
- Testing different inputs and seeing real-time results

## 👨‍💻 Author

**Aniruddha Narayan**

All algorithms are production-ready, tested, and optimized for educational purposes.

---

Enjoy exploring these fundamental algorithms! 🎉

