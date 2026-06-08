import multiprocessing

def stress():
    while True:
        pass

if __name__ == "__main__":
    processes = []

    for _ in range(multiprocessing.cpu_count()):
        p = multiprocessing.Process(target=stress)
        p.start()
        processes.append(p)