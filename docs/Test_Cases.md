# Test Cases – Disk Scheduling Simulator
 
Batangas State University – The National Engineering University, Alangilan Campus
College of Informatics and Computing Sciences
 
| | |
|---|---|
| **Course & Section** | Platform Technologies \| BSIT 2112 |
| **Team Members** | Abarico, Ivy Keith R.<br>Matira, Mark Eric N.<br>Matundan, Reinier Yvan C.<br>Valino, Kyle L. |
| **Instructor** | Mr. Joseph Cortez |
 
## Introduction
 
This document records how the Disk Scheduling Simulator was tested. The simulator is a Python program that computes the service order and total head movement of three disk scheduling algorithms – FCFS, SSTF, and SCAN (Elevator) – from a head position, a request queue, and a disk range. The tests confirm that every algorithm produces the correct service sequence and total movement, and that invalid input is rejected instead of producing wrong results.
 
**How the tests were done**
 
- Expected results were worked out by hand from the algorithm definitions before the program was run.
- Actual results are what the program produced for the same inputs.
- Each test case lists its input, the service sequence, the expected and actual total head movement, and a pass/fail status, with screenshots of the input and the output.
**Conventions used in every test**
 
- Movement per step is the absolute difference between two cylinders; total head movement is the sum of all steps.
- SCAN goes to the disk boundary (the maximum cylinder when moving right, the minimum cylinder when moving left) before reversing.
- SSTF ties go to the request that appears first in the queue.
- The minimum cylinder is 0 in every test.
## Summary
 
| ID | Description | FCFS | SSTF | SCAN | Status |
|---|---|---|---|---|---|
| TC1 | Textbook example, SCAN right | 640 | 236 | 331 | Pass |
| TC2 | Same queue, SCAN left | 640 | 236 | 236 | Pass |
| TC3 | Comma-separated queue | 642 | 208 | 332 | Pass |
| TC4 | SSTF tie (equal distance) | 40 | 40 | 308 | Pass |
| TC5 | Request equals head position | 0 | 0 | 149 | Pass |
| TC6 | All requests behind the head | 110 | 90 | 288 | Pass |
| TC7 | Head at cylinder 0 | 30 | 20 | 50 | Pass |
| IT1–IT5 | Invalid input handling | – | – | – | Pass |
 
## Valid Input Test Cases
 
### TC1 – Textbook example, SCAN right
 
**Purpose:** checks all three algorithms on a standard mixed queue; SCAN goes right to the boundary, then reverses.
 
**GIVEN**
 
| Initial head | Request queue | Minimum cylinder | Maximum cylinder | SCAN direction |
|---|---|---|---|---|
| 53 | 98 183 37 122 14 124 65 67 | 0 | 199 | Right |
 
**Expected and actual result**
 
| Algorithm | Service sequence | Expected total | Actual total |
|---|---|---|---|
| FCFS | 53 → 98 → 183 → 37 → 122 → 14 → 124 → 65 → 67 | 640 | 640 |
| SSTF | 53 → 65 → 67 → 37 → 14 → 98 → 122 → 124 → 183 | 236 | 236 |
| SCAN | 53 → 65 → 67 → 98 → 122 → 124 → 183 → 199 → 37 → 14 | 331 | 331 |
 
**Best performance:** SSTF (236)  
**Status:** Pass
 
**INPUT:**
 
![TC1 input](screenshots/tc1_input.png)
 
**OUTPUT: Summary and Best Performance, FCFS**
 
![TC1 summary and FCFS](screenshots/tc1_output.png)
 
**OUTPUT: SSTF**
 
![TC1 SSTF](screenshots/tc1_sstf.png)
 
**OUTPUT: SCAN**
 
![TC1 SCAN](screenshots/tc1_scan.png)
 
### TC2 – Same queue, SCAN left
 
**Purpose:** checks the left direction (boundary is cylinder 0) and the tie display in the Best Performance banner.
 
**GIVEN**
 
| Initial head | Request queue | Minimum cylinder | Maximum cylinder | SCAN direction |
|---|---|---|---|---|
| 53 | 98 183 37 122 14 124 65 67 | 0 | 199 | Left |
 
**Expected and actual result**
 
| Algorithm | Service sequence | Expected total | Actual total |
|---|---|---|---|
| FCFS | 53 → 98 → 183 → 37 → 122 → 14 → 124 → 65 → 67 | 640 | 640 |
| SSTF | 53 → 65 → 67 → 37 → 14 → 98 → 122 → 124 → 183 | 236 | 236 |
| SCAN | 53 → 37 → 14 → 0 → 65 → 67 → 98 → 122 → 124 → 183 | 236 | 236 |
 
**Best performance:** SSTF and SCAN (236, tie)  
**Status:** Pass
 
**INPUT:**
 
![TC2 input](screenshots/tc2_input.png)
 
**OUTPUT: Summary and Best Performance, FCFS**
 
![TC2 summary and FCFS](screenshots/tc2_output.png)
 
**OUTPUT: SSTF**
 
![TC2 SSTF](screenshots/tc2_sstf.png)
 
**OUTPUT: SCAN**
 
![TC2 SCAN](screenshots/tc2_scan.png)
 
### TC3 – Comma-separated queue
 
**Purpose:** checks that commas are accepted as separators.
 
**GIVEN**
 
| Initial head | Request queue | Minimum cylinder | Maximum cylinder | SCAN direction |
|---|---|---|---|---|
| 50 | 82,170,43,140,24,16,190 | 0 | 199 | Right |
 
**Expected and actual result**
 
| Algorithm | Service sequence | Expected total | Actual total |
|---|---|---|---|
| FCFS | 50 → 82 → 170 → 43 → 140 → 24 → 16 → 190 | 642 | 642 |
| SSTF | 50 → 43 → 24 → 16 → 82 → 140 → 170 → 190 | 208 | 208 |
| SCAN | 50 → 82 → 140 → 170 → 190 → 199 → 43 → 24 → 16 | 332 | 332 |
 
**Best performance:** SSTF (208)  
**Status:** Pass
 
**INPUT:**
 
![TC3 input](screenshots/tc3_input.png)
 
**OUTPUT: Summary and Best Performance, FCFS**
 
![TC3 summary and FCFS](screenshots/tc3_output.png)
 
**OUTPUT: SSTF**
 
![TC3 SSTF](screenshots/tc3_sstf.png)
 
**OUTPUT: SCAN**
 
![TC3 SCAN](screenshots/tc3_scan.png)
 
### TC4 – SSTF tie (equal distance)
 
**Purpose:** 40 and 60 are both 10 away from 50; the one entered first (40) is serviced first.
 
**GIVEN**
 
| Initial head | Request queue | Minimum cylinder | Maximum cylinder | SCAN direction |
|---|---|---|---|---|
| 50 | 40 60 70 | 0 | 199 | Right |
 
**Expected and actual result**
 
| Algorithm | Service sequence | Expected total | Actual total |
|---|---|---|---|
| FCFS | 50 → 40 → 60 → 70 | 40 | 40 |
| SSTF | 50 → 40 → 60 → 70 | 40 | 40 |
| SCAN | 50 → 60 → 70 → 199 → 40 | 308 | 308 |
 
**Best performance:** FCFS and SSTF (40, tie)  
**Status:** Pass
 
**INPUT:**
 
![TC4 input](screenshots/tc4_input.png)
 
**OUTPUT: Summary and Best Performance, FCFS**
 
![TC4 summary and FCFS](screenshots/tc4_output.png)
 
**OUTPUT: SSTF**
 
![TC4 SSTF](screenshots/tc4_sstf.png)
 
**OUTPUT: SCAN**
 
![TC4 SCAN](screenshots/tc4_scan.png)
 
### TC5 – Request equals head position
 
**Purpose:** a request at the head costs 0; SCAN still travels to the boundary.
 
**GIVEN**
 
| Initial head | Request queue | Minimum cylinder | Maximum cylinder | SCAN direction |
|---|---|---|---|---|
| 50 | 50 | 0 | 199 | Right |
 
**Expected and actual result**
 
| Algorithm | Service sequence | Expected total | Actual total |
|---|---|---|---|
| FCFS | 50 → 50 | 0 | 0 |
| SSTF | 50 → 50 | 0 | 0 |
| SCAN | 50 → 50 → 199 | 149 | 149 |
 
**Best performance:** FCFS and SSTF (0, tie)  
**Status:** Pass
 
**INPUT:**
 
![TC5 input](screenshots/tc5_input.png)
 
**OUTPUT: Summary and Best Performance, FCFS**
 
![TC5 summary and FCFS](screenshots/tc5_output.png)
 
**OUTPUT: SSTF**
 
![TC5 SSTF](screenshots/tc5_sstf.png)
 
**OUTPUT: SCAN**
 
![TC5 SCAN](screenshots/tc5_scan.png)
 
### TC6 – All requests behind the head
 
**Purpose:** SCAN right has nothing to service on the right but must still reach 199 before reversing.
 
**GIVEN**
 
| Initial head | Request queue | Minimum cylinder | Maximum cylinder | SCAN direction |
|---|---|---|---|---|
| 100 | 10 20 30 | 0 | 199 | Right |
 
**Expected and actual result**
 
| Algorithm | Service sequence | Expected total | Actual total |
|---|---|---|---|
| FCFS | 100 → 10 → 20 → 30 | 110 | 110 |
| SSTF | 100 → 30 → 20 → 10 | 90 | 90 |
| SCAN | 100 → 199 → 30 → 20 → 10 | 288 | 288 |
 
**Best performance:** SSTF (90)  
**Status:** Pass
 
**INPUT:**
 
![TC6 input](screenshots/tc6_input.png)
 
**OUTPUT: Summary and Best Performance, FCFS**
 
![TC6 summary and FCFS](screenshots/tc6_output.png)
 
**OUTPUT: SSTF**
 
![TC6 SSTF](screenshots/tc6_sstf.png)
 
**OUTPUT: SCAN**
 
![TC6 SCAN](screenshots/tc6_scan.png)
 
### TC7 – Head at cylinder 0
 
**Purpose:** head at the lower edge of the disk and a small disk (max 50).
 
**GIVEN**
 
| Initial head | Request queue | Minimum cylinder | Maximum cylinder | SCAN direction |
|---|---|---|---|---|
| 0 | 10 5 20 | 0 | 50 | Right |
 
**Expected and actual result**
 
| Algorithm | Service sequence | Expected total | Actual total |
|---|---|---|---|
| FCFS | 0 → 10 → 5 → 20 | 30 | 30 |
| SSTF | 0 → 5 → 10 → 20 | 20 | 20 |
| SCAN | 0 → 5 → 10 → 20 → 50 | 50 | 50 |
 
**Best performance:** SSTF (20)  
**Status:** Pass
 
**INPUT:**
 
![TC7 input](screenshots/tc7_input.png)
 
**OUTPUT: Summary and Best Performance, FCFS**
 
![TC7 summary and FCFS](screenshots/tc7_output.png)
 
**OUTPUT: SSTF**
 
![TC7 SSTF](screenshots/tc7_sstf.png)
 
**OUTPUT: SCAN**
 
![TC7 SCAN](screenshots/tc7_scan.png)
 
## Invalid Input Test Cases
 
Each case should be rejected with an **Invalid Input** dialog and no results should be produced.
 
| ID | Input | Expected message | Actual result | Status |
|---|---|---|---|---|
| IT1 | Initial head = `abc`, queue `10 4 50`, min 0, max 199 | Initial head position must be a whole number. | Rejected with the expected message | Pass |
| IT2 | Initial head = `-5`, queue `10 4 50`, min 0, max 199 | Initial head -5 is outside the range 0 to 199. | Rejected with the expected message | Pass |
| IT3 | Initial head = `50`, request queue left empty, min 0, max 199 | Request queue cannot be empty. | Rejected with the expected message | Pass |
| IT4 | Initial head = `50`, queue `98 70 37 183 43 122`, min 0, max `150` | Cylinder 183 is outside the range 0 to 150. | Rejected with the expected message | Pass |
| IT5 | Initial head = `50`, queue `98 -70 37 183 43 122`, min 0, max 199 | Cylinder -70 is outside the range 0 to 199. | Rejected with the expected message | Pass |
 
**IT1.** Initial head position must be a whole number.
 
![IT1](screenshots/it1_error.png)
 
**IT2.** Initial head -5 is outside the range 0 to 199.
 
![IT2](screenshots/it2_error.png)
 
**IT3.** Request queue cannot be empty.
 
![IT3](screenshots/it3_error.png)
 
**IT4.** Cylinder 183 is outside the range 0 to 150.
 
![IT4](screenshots/it4_error.png)
 
**IT5.** Cylinder -70 is outside the range 0 to 199.
 
![IT5](screenshots/it5_error.png)
