# 1. Project Title
 
**Disk Scheduling Simulator**
 
# 2. Description
 
The Disk Scheduling Simulator is a Python program that simulates three disk scheduling algorithms:
 
- **FCFS** – First Come, First Served: requests are serviced in the order they arrive.
- **SSTF** – Shortest Seek Time First: the request closest to the current head position is serviced next (a tie goes to the request that appears first in the queue).
- **SCAN** – Elevator: the head moves in the chosen direction servicing requests, reaches the disk boundary, then reverses and services the rest.
For each algorithm the program shows the initial head position, request queue, service sequence, movement per step (absolute difference between cylinders), and total head movement in cylinders. It also compares the three algorithms and reports the one with the lowest head movement.
 
# 3. Features
 
- Three algorithms computed from the user's input (no hard-coded outputs)
- Step-by-step movement table for every algorithm
- Input validation (whole numbers only, non-empty queue, minimum cylinder smaller than maximum, head and every request within the disk range)
- Comparison of all three algorithms, with ties reported (for example, "SSTF and SCAN")
- Selectable SCAN direction (left or right)
- Two ways to use it: a command-line interface (`main.py`) and a graphical interface (`gui.py`, built with Tkinter)
# 4. Project Structure
 
```
disk-scheduling-simulator/
├── docs/
│   ├── screenshots/
│   ├── Test_Cases.md
│   └── USER_GUIDE.md
├── src/
│   ├── fcfs.py
│   ├── gui.py
│   ├── main.py
│   ├── scan.py
│   └── sstf.py
└── README.md
```
 
| File | Purpose |
|------|---------|
| `src/fcfs.py` | FCFS algorithm, results display, and shared input prompts |
| `src/sstf.py` | SSTF algorithm and results display |
| `src/scan.py` | SCAN (Elevator) algorithm, maximum-cylinder prompt, and results display |
| `src/main.py` | Command-line program (menu-driven): input validation, runs all three algorithms, and prints the comparison |
| `src/gui.py` | Tkinter graphical interface |
| `docs/screenshots/` | Input and output screenshots used in the test cases and user guide |
 
# 5. Requirements
 
- Python 3.9 or higher
- No extra libraries are needed. Tkinter (for the GUI) comes with the standard Python installer on Windows and macOS. On Linux, install it with `sudo apt install python3-tk`.
# 6. How to Run
 
Run these from the project root folder.
 
**Command-line version**
 
```
python src/main.py
```
 
The command-line version shows a menu: enter inputs (option 1), run FCFS, SSTF, or SCAN (options 2 to 4), compare all three (option 5), open the graphical interface (option 6), or exit (option 7).
 
**Graphical version**
 
```
python src/gui.py
```
 
# 7. How to Run the Tests
 
The tests are run by hand. Each test case in [docs/Test_Cases.md](docs/Test_Cases.md) lists an input and the result the program should give.
 
1. Open [docs/Test_Cases.md](docs/Test_Cases.md) and pick a test case (TC1 to TC7 for valid input, IT1 to IT5 for invalid input).
2. Start the program:
```
python src/gui.py
```
3. Enter the test case's values: initial head position, request queue, minimum cylinder, maximum cylinder, and SCAN direction.
4. Click **RUN SIMULATION**.
5. Compare the total head movement of FCFS, SSTF, and SCAN with the **Expected total** column. The test passes when they match.
6. Click **CLEAR** before entering the next test case.
For the invalid-input cases (IT1 to IT5), the program should show an **Invalid Input** message and no results.
 
**Example (TC1)**
 
| Initial head | Request queue | Min cylinder | Max cylinder | SCAN direction |
|---|---|---|---|---|
| 53 | 98 183 37 122 14 124 65 67 | 0 | 199 | right |
 
Expected totals: FCFS = 640, SSTF = 236, SCAN = 331. Best performance: SSTF.
 
To test with the command-line version instead, run `python src/main.py`, choose **1** to enter the inputs, then choose **5** to compare all three algorithms.
 
# 8. Assumptions
 
- Movement between two cylinders is the absolute difference of their numbers.
- SCAN always travels to the disk boundary (the maximum cylinder when moving right, cylinder 0 when moving left) before reversing, even if no request is there.
- A request equal to the current head position costs 0 cylinders.
- When two requests are equally close in SSTF, the one that appears first in the queue is serviced first.
- If the last request SCAN serves before reversing is already at the boundary, no extra boundary move is added.
- Repeated cylinders in the request queue are allowed, and each one is serviced.
- The initial head position and every request must lie between the minimum and maximum cylinder.
# 9. Documentation
 
- [docs/USER_GUIDE.md](docs/USER_GUIDE.md) explains the inputs, the graphical and command-line versions, how to read the output, and the error messages.
- [docs/Test_Cases.md](docs/Test_Cases.md) contains seven valid test cases (TC1 to TC7) and five invalid-input cases (IT1 to IT5), with expected and actual results and screenshots.
# 10. Collaborators
 
| Name | Username |
|------|----------|
| Abarico, Ivy Keith R. | ivyprofen100mg |
| Matira, Mark Eric N. | Mark-Eric-22 |
| Matundan, Reinier Yvan C. | rnr-ban |
| Valino, Kyle L. | KYVLY |
 
# 11. Acknowledgement
 
The group would like to thank our course instructor, Mr. Joseph Cortez, for teaching us the concepts behind disk scheduling, for the clear guidelines in Platform Technologies, and for the guidance that helped us finish this project.
 
# 12. Closing
 
This project helped us understand how disk scheduling algorithms decide the order of requests and how that affects total head movement. We hope it is useful for anyone learning the topic.
 
Thank you for checking out our project.
 
*Batangas State University – College of Informatics and Computing Sciences*
