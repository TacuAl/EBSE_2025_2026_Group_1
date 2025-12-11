# EBSE_2025_2026_Group_1

## Assignment 1

The replication package consists of two parts:
1) An Excel sheet used to track and extract data. You can access this by using this [Google Sheets](https://docs.google.com/spreadsheets/d/1vAhDUtgpZ3KL44W3SA8DL8FXJ4fVYm2hwNHes2XjYM8/edit?usp=sharing) link.
2) Two python scripts responsble with creating plots relating to QA metrics.

 __Prerequisites to run the code__ : Python3 and pip present on the machine. 
 
 To modify the values used for the plots, you need to edit their respective arrays inside the script code. To run the code, use the following commands, in order:

1) Install the requirements from the Assignment 1 folder.
 ```bash
pip install -r requirements.txt
 ```

2) Run python script depending on which graph you want to be ploted.
 ```bash
python3 plot_QA_Frequency_criteria.py
 ```
 or
  ```bash
python3 plot_QA_Frequency_scores.py
 ```