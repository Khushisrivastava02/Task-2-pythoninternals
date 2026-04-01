# Task 2: Python Internals, Data Structures, Algorithms, Concurrency & System Design

**Student:** Khushi Srivastava  
**Course:** B.Tech CSE, IEC College of Engineering and Technology  
**Email:** khushisrivastava2802@gmail.com  

This repository contains solutions for Task 2 covering Advanced Python Internals (Q1–Q7), Data Structures & Design (Q8–Q13), Algorithms (Q14–Q20), Performance & Concurrency (Q21–Q23), and System Design (Q24–Q25). The goal is to demonstrate knowledge of Python internals, problem-solving using data structures & algorithms, concurrency handling, and system design skills.

## Folder Structure
- `python_internals/` – Q1 to Q7  
- `data_structures/` – Q8 to Q13  
- `algorithms/` – Q14 to Q20  
- `concurrency/` – Q21 to Q23  
- `system_design/` – Q24 to Q25  
- `tests/` – Unit tests for all modules  

## Setup Instructions
1. Clone the repository:
   git clone https://github.com/Khushisrivastava02/Task-2-pythoninternals.git
   cd Task-2-pythoninternals

2. Create and activate a virtual environment (Windows PowerShell):
   python -m venv venv
   .\venv\Scripts\Activate

3. Install required packages (if any):
   pip install -r requirements.txt

4. Run tests to verify:
   pytest -v

## Topics Covered
- **Python Internals (Q1–Q7):** Memory management, GIL, `_new_` vs `_init_`, staticmethod vs classmethod, custom context manager, descriptors, decorators, generators vs iterators.  
- **Data Structures & Design (Q8–Q13):** LRU Cache, Trie, Min-Heap, Insert/Delete/GetRandom in O(1), immutability, consistent hashing.  
- **Algorithms (Q14–Q20):** Kth largest element, Quick Sort, longest substring without repeating characters, cycle detection, topological sorting, number of islands, coin change (DP).  
- **Concurrency & Performance (Q21–Q23):** Threading vs multiprocessing vs asyncio, asyncio vs threading example, profiling and optimizing Python applications.  
- **System Design (Q24–Q25):** URL Shortener system, high-throughput log analytics system.  

## Notes
- All code is clean, modular, and readable.  
- Time and space complexities are explained in code comments.  
- Unit tests are provided in the `tests/` folder.