# User Guide – Disk Scheduling Simulator
 
| | |
|---|---|
| **Course & Section** | Platform Technologies \| BSIT 2112 |
| **Team Members** | Abarico, Ivy Keith R.<br>Matira, Mark Eric N.<br>Matundan, Reinier Yvan C.<br>Valino, Kyle L. |
| **Instructor** | Mr. Joseph Cortez |
 
## 1. Purpose of the Program
 
Given an initial head position and a list of cylinder requests, the simulator determines the order in which three disk scheduling algorithms would service the requests and computes the total distance travelled by the disk head. The three algorithms are described in Table 1.
 
**Table 1. Disk Scheduling Algorithms**
 
| Algorithm | Rule |
|---|---|
| **FCFS** (First-Come, First-Served) | Services requests in the order in which they were entered. |
| **SSTF** (Shortest Seek Time First) | Always services the pending request closest to the current head position. If two requests are equally close, the request entered first is serviced first. |
| **SCAN** (Elevator) | Moves in the chosen direction, servicing requests along the way, proceeds to the disk boundary, reverses, and services the remaining requests. |
 
## 2. Requirements and Setup
 
1. Install Python 3.9 or higher (https://www.python.org/downloads/).
2. Download or clone the repository and open a terminal in the project root folder (`disk-scheduling-simulator/`).
3. No additional libraries are required. On Linux, the graphical interface requires Tkinter: `sudo apt install python3-tk`.
## 3. Program Inputs
 
Table 2 lists the inputs accepted by the simulator, the rules each input must satisfy, and an example value. Both the graphical and the command-line versions ask for the same five inputs.
 
**Table 2. Program Inputs**
 
| Input | Meaning | Rules | Example |
|---|---|---|---|
| **Initial head position** | Cylinder where the head starts. | Whole number from the minimum to the maximum cylinder. | 53 |
| **Request queue** | Cylinders waiting to be serviced, in arrival order. | Whole numbers separated by spaces or commas; must not be empty; every value from the minimum to the maximum cylinder. | 98 183 37 122 14 124 65 67 |
| **Minimum cylinder** | Lowest cylinder on the disk. | Whole number, less than the maximum cylinder. | 0 |
| **Maximum cylinder** | Highest cylinder on the disk; used as the SCAN boundary when moving right. | Whole number, greater than the minimum cylinder. | 199 |
| **Initial SCAN direction** | Direction in which the head moves first. | `right` (toward higher cylinders) or `left` (toward lower cylinders). | right |
 
**Note:** When SCAN moves right, the boundary is the maximum cylinder; when it moves left, the boundary is the minimum cylinder.
 
## 4. Using the Graphical Interface
 
### 4.1 Running a Simulation
 
Start the graphical interface with the command `python src/gui.py`, then perform the following steps.
 
1. Type the **Initial Head Position**.
2. Type the **Request Queue** (spaces or commas between numbers).
3. Type the **Minimum Cylinder** and the **Maximum Cylinder**.
4. Select the **Initial SCAN Direction** (`right` or `left`) from the dropdown list.
5. Click **RUN SIMULATION**.
6. Click **CLEAR** to empty the input fields and start over.
![Figure 1. Main window after running TC1](screenshots/tc1_output.png)
 
### 4.2 Reading the Results
 
- **Summary cards** (FCFS, SSTF, SCAN) show the total head movement of each algorithm, in cylinders.
- **Best Performance banner** names the algorithm with the lowest total. If two or more algorithms tie, all are named.
- **Tabs** (FCFS, SSTF, SCAN) each show the Service Sequence (the order in which cylinders are visited, beginning with the initial head position), the Total Head Movement (the sum of all step movements), and a table with the columns Step, From, To, Movement, and Note. For SCAN, the step that reaches the disk boundary is marked **Disk boundary** in the Note column.
**Worked example.** Head `53`, queue `98 183 37 122 14 124 65 67`, minimum `0`, maximum `199`, direction `right`:
 
| Algorithm | Service sequence | Total |
|---|---|---|
| FCFS | 53 → 98 → 183 → 37 → 122 → 14 → 124 → 65 → 67 | 640 |
| SSTF | 53 → 65 → 67 → 37 → 14 → 98 → 122 → 124 → 183 | 236 |
| SCAN | 53 → 65 → 67 → 98 → 122 → 124 → 183 → 199 → 37 → 14 | 331 |
 
The banner reads **BEST PERFORMANCE: SSTF WITH 236 CYLINDERS**.
 
### 4.3 Error Messages
 
If an input is invalid, a dialog titled **Invalid Input** appears and no calculation is performed. Correct the field named in the message and click **RUN SIMULATION** again. Table 3 lists the possible messages and the corrective action for each.
 
**Table 3. Error Messages and Corrective Actions**
 
| Error Message | Corrective Action |
|---|---|
| Initial head position must be a whole number. | Use digits only, with no letters or decimals. |
| Minimum cylinder must be a whole number. | Use digits only in the Minimum Cylinder field. |
| Maximum cylinder must be a whole number. | Use digits only in the Maximum Cylinder field. |
| Request queue cannot be empty. | Enter at least one cylinder. |
| Request queue must contain whole numbers only. | Use whole numbers separated by spaces or commas. |
| Disk minimum must be less than disk maximum. | Correct the disk range so the minimum is the smaller value. |
| Initial head N is outside the range MIN to MAX. | Enter a head position within the disk range. |
| Cylinder N is outside the range MIN to MAX. | Remove or correct the request that is outside the disk range (this includes negative numbers). |
 
## 5. Using the Command-Line Interface
 
### 5.1 Running a Simulation
 
Start the command-line interface with the command `python src/main.py`. The program shows a menu:
 
```
1. Enter / change inputs
2. FCFS
3. SSTF
4. SCAN (Elevator)
5. Compare Algorithms
6. Open Graphical Interface
7. Exit
```
 
1. Choose **1**. The program asks for the inputs in this order:
   - Disk minimum cylinder: `0`
   - Disk maximum cylinder: `199`
   - Initial head position: `53`
   - Request queue (separate with spaces or commas): `98 183 37 122 14 124 65 67`
   - Initial SCAN direction (left/right): `right`
2. Choose **2**, **3**, or **4** to see the result of one algorithm, or **5** to see all three followed by the comparison.
3. Choose **1** again at any time to change the inputs. Choose **7** to exit.
If an algorithm is chosen before any inputs are entered, the program asks for them first. If a value is not a whole number, or the inputs are out of range, the program prints a message and asks again.
 
### 5.2 Reading the Output
 
**Table 4. Command-Line Output**
 
| Line | Meaning |
|---|---|
| **Initial Head** | Where the head starts. |
| **Request Queue** | The requests exactly as entered. |
| **SCAN Direction** | The direction chosen (SCAN only). |
| **Service Sequence** | Order of cylinders visited, not counting the starting head position. |
| **Step table** | One row per move showing Step, From, To, and Movement, where Movement is the absolute value of (To − From). |
| **Total Head Movement** | Sum of all movements, in cylinders. |
 
The SCAN service sequence includes the boundary cylinder (for example, 199) because the head must travel there before reversing, even if no request was made for that cylinder. That step is marked **Disk boundary** in the Note column.
 
Option **5** ends with an **Algorithm Comparison** table listing the three totals side by side, followed by the line *Lowest total head movement: algorithm (n cylinders)*. If algorithms tie, their names are joined with "and".
 
## 6. Troubleshooting
 
**Table 5. Common Problems and Solutions**
 
| Problem | Solution |
|---|---|
| `ModuleNotFoundError: No module named 'tkinter'` | Install Tkinter (`sudo apt install python3-tk` on Linux; reinstall Python with the tcl/tk option on Windows or macOS). |
| `python` is not recognized | Try `python3` or `py` instead. |
| `No module named 'main'` or `'gui'` | Run the command from the project root folder, for example `python src/gui.py`. |
| Old results are still showing | Click **CLEAR** (GUI) or choose option **1** (CLI), then enter the new values. |
