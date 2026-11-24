# Disk Scheduling Simulator

*Batangas State University – The National Engineering University*
College of Informatics and Computing Sciences
PT 101 – Platform Technologies | 1st Semester AY 2026-2027
Final Project – Topic 4: Disk Scheduling (FCFS, SSTF, Elevator/SCAN)

## Group Members

| Name | Username |
|------|----------|
| Abarico, Ivy Keith R. | ivyprofen100mg |
| Matira, Mark Eric N.| Mark-Eric-22 |
| Matundan, Reinier Yvan C. | rnr-ban |
|   Valino, Kyle L.| KYVLY |


## Description

The Disk Scheduling Simulator is a program written in Python that simulates three disk scheduling algorithms:

- *FCFS* – First Come, First Served
- *SSTF* – Shortest Seek Time First
- *SCAN* – Elevator algorithm (reaches the disk boundary before reversing)

For each algorithm the program shows the initial head position, request queue, service sequence, movement per step, and total head movement in cylinders. It can also compare all three algorithms.

## Project Structure

disk-scheduling-simulator/
    docs/
        TESTING.md
        USER_GUIDE.md
    src/
        fcfs.py
        main.py
        scan.py
        sstf.py
    tests/
        test_disk_scheduling.py
    README.md

## How to Run

Requires Python 3.8 or higher. No extra libraries are needed.

python src/main.py

## How to Run the Tests

python tests/test_disk_scheduling.py -v

## Documentation

- docs/USER_GUIDE.md explains the inputs, menu, and how to read the output.
- docs/TESTING.md contains the test cases with expected and actual results.

## Acknowledgement

The group would like to thank our course instructor, Mr.Joseph Cortez, for teaching us the concepts behind disk scheduling, for the clear guidelines in Platform Technologies, and for the guidance that helped us finish this project.

## Closing

This project helped us understand how disk scheduling algorithms decide the order of requests and how that affects total head movement. We hope it is useful for anyone learning the topic.

Thank you for checking out our project.

*Batangas State University – College of Informatics and Computing Sciences*