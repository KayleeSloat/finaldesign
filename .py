import random
import math
import time

# ============================================
# PART 1: GENETIC ALGORITHM (TSP)
# ============================================

def create_cities(n):
    """Generate random cities (x, y)"""
    return [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(n)]

def distance(city1, city2):
    """Euclidean distance"""
    return math.hypot(city1[0] - city2[0], city1[1] - city2[1])

def total_distance(route, cities):
    """Compute total route length"""
    dist = 0
    for i in range(len(route)):
        dist += distance(cities[route[i]], cities[route[(i+1) % len(route)]])
    return dist

def create_population(size, num_cities):
    """Create initial random population"""
    return [random.sample(range(num_cities), num_cities) for _ in range(size)]

def tournament_select(population, fitnesses, k=3):
    """Tournament selection"""
    best_idx = random.randint(0, len(population)-1)
    for _ in range(k-1):
        idx = random.randint(0, len(population)-1)
        if fitnesses[idx] < fitnesses[best_idx]:  # lower distance is better
            best_idx = idx
    return population[best_idx]

def ordered_crossover(parent1, parent2):
    """Ordered crossover (OX) for TSP"""
    size = len(parent1)
    start, end = sorted(random.sample(range(size), 2))
    child = [None] * size
    child[start:end+1] = parent1[start:end+1]
    p2_idx = 0
    for i in range(size):
        if child[i] is None:
            while parent2[p2_idx] in child:
                p2_idx += 1
            child[i] = parent2[p2_idx]
    return child

def swap_mutate(route, mutation_rate=0.02):
    """Swap mutation"""
    for i in range(len(route)):
        if random.random() < mutation_rate:
            j = random.randint(0, len(route)-1)
            route[i], route[j] = route[j], route[i]
    return route

def genetic_algorithm_tsp(cities, pop_size=100, generations=500, mutation_rate=0.02):
    num_cities = len(cities)
    population = create_population(pop_size, num_cities)
    best_route = None
    best_distance = float('inf')
    
    for gen in range(generations):
        fitnesses = [total_distance(route, cities) for route in population]
        
        # Track best
        gen_best = min(fitnesses)
        if gen_best < best_distance:
            best_distance = gen_best
            best_route = population[fitnesses.index(gen_best)]
        
        # Create new population
        new_population = []
        for _ in range(pop_size):
            p1 = tournament_select(population, fitnesses)
            p2 = tournament_select(population, fitnesses)
            child = ordered_crossover(p1, p2)
            child = swap_mutate(child, mutation_rate)
            new_population.append(child)
        population = new_population
    
    return best_route, best_distance

# ============================================
# PART 2: NUMBER-THEORETIC ALGORITHM (Miller-Rabin)
# ============================================

def is_probable_prime(n, k=10):
    """Miller-Rabin primality test"""
    if n < 2: return False
    if n in (2, 3): return True
    if n % 2 == 0: return False
    
    # Write n-1 = d * 2^r
    r, d = 0, n-1
    while d % 2 == 0:
        d //= 2
        r += 1
    
    def check_composite(a):
        """Witness for compositeness"""
        x = pow(a, d, n)
        if x == 1 or x == n-1:
            return False
        for _ in range(r-1):
            x = pow(x, 2, n)
            if x == n-1:
                return False
        return True
    
    # Test k random bases
    for _ in range(k):
        a = random.randint(2, n-2)
        if check_composite(a):
            return False
    return True

def find_n_primes(n):
    """Find first n primes using Miller-Rabin"""
    primes = []
    candidate = 2
    while len(primes) < n:
        if is_probable_prime(candidate):
            primes.append(candidate)
        candidate += 1
    return primes

# ============================================
# DEMO & ANALYSIS
# ============================================

def analyze_complexity():
    print("\n" + "="*60)
    print("COMPLEXITY ANALYSIS")
    print("="*60)
    print("\n1. Genetic Algorithm (TSP):")
    print("   - Time: O(generations * pop_size * num_cities)")
    print("   - Memory: O(pop_size * num_cities)")
    print("   - Difficulty: Moderate (tuning parameters is key)")
    
    print("\n2. Miller-Rabin Primality Test:")
    print("   - Time: O(k * log^3 n) (polynomial in digits)")
    print("   - Memory: O(log n) (constant small overhead)")
    print("   - Difficulty: Easy (clear number theory background)")

def run_demo():
    print("\n" + "="*60)
    print("GENETIC ALGORITHM (TSP) DEMO")
    print("="*60)
    cities = create_cities(10)
    print(f"Cities: {len(cities)} random coordinates")
    start = time.time()
    route, dist = genetic_algorithm_tsp(cities, pop_size=50, generations=200)
    elapsed = time.time() - start
    print(f"Best route: {route}")
    print(f"Total distance: {dist:.2f}")
    print(f"Time: {elapsed:.3f} seconds")
    
    print("\n" + "="*60)
    print("MILLER-RABIN PRIMALITY TEST DEMO")
    print("="*60)
    start = time.time()
    primes = find_n_primes(20)
    elapsed = time.time() - start
    print(f"First 20 primes: {primes}")
    print(f"All are prime? {all(is_probable_prime(p) for p in primes)}")
    print(f"Time: {elapsed:.3f} seconds")
    
    # Test some large numbers
    test_nums = [10**9 + 7, 10**9 + 9, 10**9 + 21]
    print("\nLarge number primality tests:")
    for n in test_nums:
        print(f"  {n}: {'Prime' if is_probable_prime(n) else 'Composite'}")
    
    analyze_complexity()

if __name__ == "__main__":
    random.seed(42)  # reproducibility
    run_demo()
