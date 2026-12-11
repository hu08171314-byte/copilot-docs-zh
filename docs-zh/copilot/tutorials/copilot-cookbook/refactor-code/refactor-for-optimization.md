# 为性能优化而重构

Copilot Chat 可以建议加快运行速度缓慢的代码的方法。

现有代码可能能正常运行，但效率低下，会导致性能瓶颈。 可能影响性能的编码示例包括低效循环、不必要的计算和过度的内存分配。

Copilot Chat 可以识别性能热点并建议重构策略，例如优化数据结构（例如，使用哈希地图而不是数组）、减少冗余计算以及提高算法效率。 它还可以推荐缓存机制或并行化操作以提高性能。

## 示例方案

下面的 Python 代码打印前 10,000 个质数中每 1000 个质数。 代码包含计时器，并在输出的最后一行打印运行所需时间。 程序运行需要几秒钟才能完成。

```python id=slow-prime
import time

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def every_1000th_prime():
    primes = []
    num = 2
    while len(primes) < 10000:
        if is_prime(num):
            primes.append(num)
        num += 1
    return [primes[i] for i in range(999, 10000, 1000)]

if __name__ == "__main__":
    start_time = time.time()
    primes = every_1000th_prime()
    for prime in primes:
        print(prime)
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Time taken: {elapsed_time:.10f} seconds")
```

## 示例提示

```copilot copy prompt ref=slow-prime
Optimize this code for performance
```

## 示例响应

Copilot 建议使用筛函数来更高效地生成质数。 如果运行此程序，完成时间将缩短至不到一秒。

> [!NOTE]
> Copilot Chat 响应是不确定的，因此你可能会得到与此处所示的响应不同的响应。

```python
import time

def sieve_of_eratosthenes(limit):
    sieve = [True] * (limit + 1)
    sieve[0] = sieve[1] = False
    for start in range(2, int(limit**0.5) + 1):
        if sieve[start]:
            for multiple in range(start*start, limit + 1, start):
                sieve[multiple] = False
    return [num for num, is_prime in enumerate(sieve) if is_prime]

def every_1000th_prime():
    limit = 105000  # Higher than needed to ensure 10,000 primes
    primes = sieve_of_eratosthenes(limit)
    return [primes[i] for i in range(999, 10000, 1000)]

if __name__ == "__main__":
    start_time = time.time()
    primes = every_1000th_prime()
    for prime in primes:
        print(prime)
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Time taken: {elapsed_time:.10f} seconds")
```

## 延伸阅读

* [GitHub Copilot的提示工程](/zh/copilot/concepts/prompting-and-context/prompt-engineering)
* [使用 GitHub Copilot 的最佳做法](/zh/copilot/get-started/best-practices)