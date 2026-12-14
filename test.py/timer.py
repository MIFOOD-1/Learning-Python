"""
# Homegrown timing tools for function calls.
# Does total time, best-of time, and best-of-totals time
# Любительские инструменты для измерения времени выполнения вызовов функций. 
# Определяют суммарное время, лучшее время и лучшее суммарное время 
"""
import time, sys
timer = time.perf_counter if sys.platform[:3] == 'win' else time.time

def total(reps, func, *pargs, **kargs):
    """
    Total time to run func() reps times.
    Rerurn (total time, last result)
    Суммарное время выполнения func() reps pas
    Возвращает (суммарное время, последний резульат)
    """
    repslist = list(range(reps))
    start = timer()
    for i in repslist:
        ret = func(*pargs, **kargs)
    elapsed = timer() - start
    return(elapsed, ret)

def bestof(reps, func, *pargs, **kargs):
    """Quickest func() among reps runs.
    Returns(best time, last resukt)
    Самая быстрая функция func() среди reps запусков.
    Возвращает (лучшее время, последний результат)
    """
    best = 2 ** 32
    for i in range(reps):
        start = timer()
        ret = func(*pargs, **kargs)
        elapsed = timer() - start
        if elapsed < best: best = elapsed
    return(best, ret)

def bestoftotal(resp1, resp2, func, *pargs, **kargs):
    """
    Best of totals:
    (best of reps1 runs of (total of reps2 runs of func))
    Лучшее суммарное время:
    (лучшее время из reps1 запусков(суманое время resp2 запусков func))
    """
    return bestof(resp1, total, resp2, func, *pargs, **kargs)

