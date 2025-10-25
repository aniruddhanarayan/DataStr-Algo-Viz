"""
Algorithm Visualizer MVP
Created for: Aniruddha Narayan
Features: Merge Sort, String Matching, and TSP with visual explanations
"""

from flask import Flask, render_template, request, jsonify
import time
import threading
import itertools

app = Flask(__name__)

# ==================== MERGE SORT ====================
def merge(left, right):
    """Merge two sorted arrays"""
    result = []
    i = j = 0
    
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(arr):
    """Standard merge sort - O(n log n) time, O(n) space"""
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    
    return merge(left, right)


def merge_sort_multithreaded(arr, max_threads=4):
    """Multithreaded merge sort for better performance on large arrays"""
    if len(arr) <= 1:
        return arr
    
    mid = len(arr) // 2
    left_part = arr[:mid]
    right_part = arr[mid:]
    
    if max_threads > 1:
        left_sorted = [None]
        right_sorted = [None]
        
        def sort_left():
            left_sorted[0] = merge_sort_multithreaded(left_part, max_threads // 2)
        
        def sort_right():
            right_sorted[0] = merge_sort_multithreaded(right_part, max_threads // 2)
        
        left_thread = threading.Thread(target=sort_left)
        right_thread = threading.Thread(target=sort_right)
        
        left_thread.start()
        right_thread.start()
        
        left_thread.join()
        right_thread.join()
        
        return merge(left_sorted[0], right_sorted[0])
    else:
        left = merge_sort(left_part)
        right = merge_sort(right_part)
        return merge(left, right)


# ==================== STRING MATCHING ====================
def naive_string_matching(text, pattern):
    """
    Naive/Brute force string matching
    Time: O(n*m) where n=len(text), m=len(pattern)
    Space: O(1)
    """
    n = len(text)
    m = len(pattern)
    positions = []
    
    for i in range(n - m + 1):
        j = 0
        while j < m and text[i + j] == pattern[j]:
            j += 1
        
        if j == m:
            positions.append(i)
    
    return positions


def rabin_karp(text, pattern, prime=101):
    """
    Rabin-Karp string matching using rolling hash
    Average Time: O(n+m), Worst: O(n*m)
    Space: O(1)
    """
    n = len(text)
    m = len(pattern)
    d = 256
    positions = []
    
    if m > n:
        return positions
    
    pattern_hash = 0
    text_hash = 0
    h = 1
    
    for i in range(m - 1):
        h = (h * d) % prime
    
    for i in range(m):
        pattern_hash = (d * pattern_hash + ord(pattern[i])) % prime
        text_hash = (d * text_hash + ord(text[i])) % prime
    
    for i in range(n - m + 1):
        if pattern_hash == text_hash:
            if text[i:i+m] == pattern:
                positions.append(i)
        
        if i < n - m:
            text_hash = (d * (text_hash - ord(text[i]) * h) + ord(text[i + m])) % prime
            
            if text_hash < 0:
                text_hash += prime
    
    return positions


# ==================== TSP ====================
def calculate_tour_cost(distance_matrix, tour):
    """Calculate total cost of a tour"""
    cost = 0
    for i in range(len(tour)):
        cost += distance_matrix[tour[i]][tour[(i + 1) % len(tour)]]
    return cost


def tsp_brute_force(distance_matrix):
    """
    Exact TSP solution using brute force
    Time: O(n!), Space: O(n)
    """
    n = len(distance_matrix)
    cities = list(range(n))
    min_path = None
    min_cost = float('inf')
    
    for perm in itertools.permutations(cities[1:]):
        path = [0] + list(perm)
        cost = calculate_tour_cost(distance_matrix, path)
        
        if cost < min_cost:
            min_cost = cost
            min_path = path
    
    return min_path, min_cost


def tsp_dynamic_programming(distance_matrix):
    """
    Exact TSP using dynamic programming (Held-Karp algorithm)
    Time: O(n^2 * 2^n), Space: O(n * 2^n)
    """
    n = len(distance_matrix)
    memo = {}
    
    def dp(mask, pos):
        if mask == (1 << n) - 1:
            return distance_matrix[pos][0], 0
        
        if (mask, pos) in memo:
            return memo[(mask, pos)]
        
        min_cost = float('inf')
        best_next = -1
        
        for next_city in range(n):
            if not (mask & (1 << next_city)):
                new_mask = mask | (1 << next_city)
                cost = distance_matrix[pos][next_city] + dp(new_mask, next_city)[0]
                
                if cost < min_cost:
                    min_cost = cost
                    best_next = next_city
        
        memo[(mask, pos)] = (min_cost, best_next)
        return memo[(mask, pos)]
    
    min_cost, _ = dp(1, 0)
    
    path = [0]
    mask = 1
    pos = 0
    
    while len(path) < n:
        _, next_city = memo[(mask, pos)]
        path.append(next_city)
        mask |= (1 << next_city)
        pos = next_city
    
    return path, min_cost


def tsp_nearest_neighbor(distance_matrix, start=0):
    """
    Greedy nearest neighbor approximation
    Time: O(n^2), Space: O(n)
    """
    n = len(distance_matrix)
    unvisited = set(range(n))
    path = [start]
    unvisited.remove(start)
    total_cost = 0
    
    current = start
    while unvisited:
        nearest = min(unvisited, key=lambda x: distance_matrix[current][x])
        total_cost += distance_matrix[current][nearest]
        path.append(nearest)
        unvisited.remove(nearest)
        current = nearest
    
    total_cost += distance_matrix[current][start]
    
    return path, total_cost


def tsp_2opt(distance_matrix, initial_tour=None):
    """
    2-opt local search improvement
    Time: O(n^2) per iteration
    """
    n = len(distance_matrix)
    
    if initial_tour is None:
        tour, _ = tsp_nearest_neighbor(distance_matrix)
    else:
        tour = initial_tour[:]
    
    improved = True
    while improved:
        improved = False
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                new_tour = tour[:i] + tour[i:j+1][::-1] + tour[j+1:]
                
                if calculate_tour_cost(distance_matrix, new_tour) < calculate_tour_cost(distance_matrix, tour):
                    tour = new_tour
                    improved = True
                    break
            if improved:
                break
    
    return tour, calculate_tour_cost(distance_matrix, tour)


# ==================== FLASK ROUTES ====================
@app.route('/')
def index():
    return render_template('index.html')


@app.route('/run_merge_sort', methods=['POST'])
def run_merge_sort():
    data = request.json
    arr = data.get('array', [])
    use_multithreading = data.get('multithreading', False)
    
    start_time = time.time()
    if use_multithreading:
        sorted_arr = merge_sort_multithreaded(arr.copy())
    else:
        sorted_arr = merge_sort(arr.copy())
    elapsed_time = time.time() - start_time
    
    return jsonify({
        'original': arr,
        'sorted': sorted_arr,
        'time': f'{elapsed_time * 1000:.4f} ms',
        'method': 'Multithreaded' if use_multithreading else 'Regular'
    })


@app.route('/run_string_matching', methods=['POST'])
def run_string_matching():
    data = request.json
    text = data.get('text', '')
    pattern = data.get('pattern', '')
    algorithm = data.get('algorithm', 'naive')
    
    start_time = time.time()
    if algorithm == 'naive':
        positions = naive_string_matching(text, pattern)
    else:
        positions = rabin_karp(text, pattern)
    elapsed_time = time.time() - start_time
    
    return jsonify({
        'text': text,
        'pattern': pattern,
        'positions': positions,
        'time': f'{elapsed_time * 1000:.4f} ms',
        'algorithm': 'Naive' if algorithm == 'naive' else 'Rabin-Karp'
    })


@app.route('/run_tsp', methods=['POST'])
def run_tsp():
    data = request.json
    distance_matrix = data.get('matrix', [])
    algorithm = data.get('algorithm', 'nearest_neighbor')
    
    start_time = time.time()
    
    if algorithm == 'brute_force':
        path, cost = tsp_brute_force(distance_matrix)
    elif algorithm == 'dynamic_programming':
        path, cost = tsp_dynamic_programming(distance_matrix)
    elif algorithm == 'nearest_neighbor':
        path, cost = tsp_nearest_neighbor(distance_matrix)
    else:  # 2opt
        path, cost = tsp_2opt(distance_matrix)
    
    elapsed_time = time.time() - start_time
    
    return jsonify({
        'path': path,
        'cost': cost,
        'time': f'{elapsed_time * 1000:.4f} ms',
        'algorithm': algorithm.replace('_', ' ').title()
    })


if __name__ == '__main__':
    app.run(debug=True, port=5000)

