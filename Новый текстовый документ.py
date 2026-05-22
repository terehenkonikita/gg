import time
import numpy as np

N = 2048

print(f"Генерация матриц размера {N}x{N}...")

A = np.random.rand(N, N).astype(np.float32)
B = np.random.rand(N, N).astype(np.float32)

operations_count = 2 * (N ** 3)
print(f"Количество операций для матриц {N}x{N}: {operations_count}")
print("-" * 50)


print("Вариант 1: Классическая формула (малый тест 30x30)")

test_N = 30
C1_test = np.zeros((test_N, test_N), dtype=np.float32)

start_time = time.time()
for i in range(test_N):
    for j in range(test_N):
        for k in range(test_N):
            C1_test[i][j] += A[i][k] * B[k][j]
end_time = time.time()

t1_test = end_time - start_time
c1_test = 2 * (test_N ** 3)
p1_test = c1_test / t1_test * 10**-6

print(f"Время для 30x30: {t1_test:.6f} сек.")
print(f"Производительность для 30x30: {p1_test:.2f} MFlops")
print("-" * 50)


print("Вариант 2: Библиотека BLAS (NumPy)")

start_time = time.time()
C2 = np.dot(A, B)
end_time = time.time()

t2 = end_time - start_time
p2 = operations_count / t2 * 10**-6

print(f"Время работы: {t2:.6f} сек.")
print(f"Производительность: {p2:.2f} MFlops")
print("-" * 50)


print("Вариант 3: Оптимизированный алгоритм")

start_time = time.time()

B_transposed = B.T 
C3 = np.zeros((N, N), dtype=np.float32)

for i in range(N):
    for j in range(N):
        C3[i][j] = np.sum(A[i] * B_transposed[j])

end_time = time.time()

t3 = end_time - start_time
p3 = operations_count / t3 * 10**-6

print(f"Время работы: {t3:.6f} сек.")
print(f"Производительность: {p3:.2f} MFlops")
print("-" * 50)


print("\nАНАЛИЗ И СРАВНЕНИЕ:")
print(f"1. Классический метод: Слишком медленный для N=2048.")
print(f"2. Библиотечный BLAS: Скорость: {p2:.2f} MFlops.")
print(f"3. Оптимизированный метод: Скорость: {p3:.2f} MFlops.")

percent = (p3 / p2) * 100
print(f"Соотношение Варианта 3 к Варианту 2: {percent:.2f}%")

if percent >= 30:
    print("Успех! Производительность Варианта 3 выше требуемых 30% от BLAS.")
else:
    print("Производительность ниже 30%.")
